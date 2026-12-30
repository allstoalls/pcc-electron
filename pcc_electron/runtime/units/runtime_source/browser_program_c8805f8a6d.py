# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_browser_program_ts_ScriptResource_4080780aa6(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663632373236663737373336353732356637303732366636373732363136643566373437335f733533363337323639373037343532363537333666373537323633363535663334333933303335"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_url_28e5ebabd9(self):
        return self._cell(0)

    @property
    def _slot_module_120970d812(self):
        return self._cell(1)

class Type_t2p_rt_browser_program_ts_JsBrowserProgr_d0f13ed9fb(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663632373236663737373336353732356637303732366636373732363136643566373437335f73346137333432373236663737373336353732353037323666363737323631366435663337333733313330"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_media_721c9525ad(self):
        return self._cell(1)

    @property
    def _slot_namespace_9359f3bb2e(self):
        return self._cell(2)

class Type_t2p_rt_browser_program_ts_JsDesktopReply_5006b4c6aa(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663632373236663737373336353732356637303732366636373732363136643566373437335f7334613733343436353733366237343666373035323635373036633739356633313337333333303337"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(1)

class Type_t2p_rt_browser_program_ts_DocumentTransp_f0e5a8191f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663632373236663737373336353732356637303732366636373732363136643566373437335f7334343666363337353664363536653734353437323631366537333730366637323734356633313337333333353338"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_exchange_ab27b729d9(self):
        return self._cell(0)

class Type_t2p_rt_browser_program_ts_DocumentSocket_4872ba8f11(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663632373236663737373336353732356637303732366636373732363136643566373437335f7334343666363337353664363536653734353336663633366236353734356633313338333233313330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_state_4ba69735ca(self):
        return self._cell(1)

    @property
    def _slot_id_a56145270c(self):
        return self._cell(2)

    @property
    def _slot_path_a0af9f865b(self):
        return self._cell(3)

    @property
    def _slot_origin_181fdd46fc(self):
        return self._cell(4)

    @property
    def _slot_connected_12a7bd86e0(self):
        return self._cell(5)

class Type_t2p_rt_browser_program_ts_DocumentReques_1eb87b9f78(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663632373236663737373336353732356637303732366636373732363136643566373437335f73343436663633373536643635366537343532363537313735363537333734356633323334333833373336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_result_f6a214f7a5(self):
        return self._cell(0)

    @property
    def _slot_signal_d041924c15(self):
        return self._cell(1)

    @property
    def _slot_path_a0af9f865b(self):
        return self._cell(2)

    @property
    def _slot_body_230d8358dc(self):
        return self._cell(3)

def fn_t2p_rt_browser_program_ts_jsBrowserAddAu_fd6033da26(state, local_t2p_l21231_392f66fc07_0, local_t2p_l21232_476353d2f3_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserAddAu_fd6033da26"
    with state._heap.frame(state, (local_t2p_l21231_392f66fc07_0, local_t2p_l21232_476353d2f3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l21233_2073f2c89f_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l21233_2073f2c89f_3)
                    value_6 = value_5
                local_t2p_l21234_51b9e0dcb0_6 = value_6
                _roots.scopes[-1].append(local_t2p_l21234_51b9e0dcb0_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = state.global_t2p_rt_browser_program_ts_authorSheets_3_d879428121.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21231_392f66fc07_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l21234_51b9e0dcb0_6
                if not isinstance(value_8, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_8.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                value_11 = _roots.keep(value_8.entries.get(id(value_9)))
                if value_11 is None:
                    value_12 = value_10
                else:
                    value_12 = value_11[1]
                value_13 = _roots.keep(value_12)
                local_t2p_l21235_b335bc538e_13 = value_13
                _roots.scopes[-1].append(local_t2p_l21235_b335bc538e_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l21235_b335bc538e_13
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l21232_476353d2f3_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = value_16.capacity
                try:
                    value_16.cells.append(_Cell(value_17))
                    value_19 = len(value_16.cells)
                    value_16.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
                    if value_16.capacity != value_18:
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
            _stmt_stack.append([])
            try:
                value_20 = state.global_t2p_rt_browser_program_ts_authorSheets_3_d879428121.get()
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l21231_392f66fc07_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l21235_b335bc538e_13
                if not isinstance(value_20, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_20.check(state._heap, value_21, 1, "t2p: invalid weak-table handle")
                value_20.set_entry(value_21, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9 = False
def fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9(state, local_t2p_l21236_39421c4d72_0, local_t2p_l21237_7771dfad91_1, local_t2p_l21238_0c0dc13e56_2) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9"
    global _linked_fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9, unit_0e067794d24b, unit_683cb9785c52, unit_79b938eedb28, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import browser_animation_css_045e3ced04 as unit_683cb9785c52
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9 = True
    with state._heap.frame(state, (local_t2p_l21236_39421c4d72_0, local_t2p_l21237_7771dfad91_1, local_t2p_l21238_0c0dc13e56_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l21239_7be7f7b539_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l21239_7be7f7b539_4)
                    value_7 = value_6
                local_t2p_l21240_8277919c11_7 = value_7
                _roots.scopes[-1].append(local_t2p_l21240_8277919c11_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = state.global_t2p_rt_browser_program_ts_authorSheets_3_d879428121.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l21237_7771dfad91_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l21240_8277919c11_7
                if not isinstance(value_9, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_9.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
                value_12 = _roots.keep(value_9.entries.get(id(value_10)))
                if value_12 is None:
                    value_13 = value_11
                else:
                    value_13 = value_12[1]
                value_14 = _roots.keep(value_13)
                local_t2p_l21241_51fc8ff034_14 = value_14
                _roots.scopes[-1].append(local_t2p_l21241_51fc8ff034_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l21241_51fc8ff034_14
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_20 == 0.0
                if value_21:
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
                value_22 = local_t2p_l21236_39421c4d72_0.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[12].get() if value_23._addressed & (1 << 12) else value_23._fields[12])
                _stmt_stack[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = len(value_25.cells)
                value_27 = int(value_26) & ((1 << 64) - 1)
                value_28 = float(value_27)
                value_29 = value_28 != 0.0
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("t2p: mixed linked and bundled CSS needs a single source order")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_30)
                        _stmt_stack[-1].append(value_31)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_32 = _Vector([], 0)
                        local_t2p_l21242_0e5823c01a_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l21242_0e5823c01a_32)
                    value_35 = value_34
                local_t2p_l21243_1ad058f522_35 = value_35
                _roots.scopes[-1].append(local_t2p_l21243_1ad058f522_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l21244_dd1460c16b_36 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_38 = local_t2p_l21244_dd1460c16b_36
                            value_39 = local_t2p_l21241_51fc8ff034_14
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            value_41 = len(value_40.cells)
                            value_42 = int(value_41) & ((1 << 64) - 1)
                            value_43 = float(value_42)
                            value_44 = value_38 < value_43
                            value_45 = value_44
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_45:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l21243_1ad058f522_35
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l21241_51fc8ff034_14
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l21244_dd1460c16b_36
                                value_51 = value_50
                                if math.isnan(value_51):
                                    value_51 = 0
                                elif math.isinf(value_51):
                                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                else:
                                    value_51 = int(value_51)
                                value_52 = int(value_51) & ((1 << 64) - 1)
                                if value_52 < 0 or value_52 >= len(value_49.cells):
                                    raise PortableFault(1, None)
                                value_53 = value_49.cells[value_52].get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(0.0)
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell("path")
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_54, value_55, value_56)
                                value_58 = value_47.capacity
                                try:
                                    value_47.cells.append(_Cell(value_57))
                                    value_59 = len(value_47.cells)
                                    value_47.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                                    if value_47.capacity != value_58:
                                        value_47.owner = object()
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
                                value_60 = local_t2p_l21244_dd1460c16b_36
                                value_61 = value_60 + 1.0
                                local_t2p_l21244_dd1460c16b_36 = value_61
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
                        value_62 = local_t2p_l21241_51fc8ff034_14
                        value_63 = local_t2p_l21243_1ad058f522_35
                        value_64 = unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssCatalog_360____efa6143935(value_62, value_63)
                        local_t2p_l21245_f14a3a6610_64 = _roots.bind(_Cell(value_64))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = _roots.keep(local_t2p_l21245_f14a3a6610_64)
                    value_67 = value_66
                local_t2p_l21246_bbeed984c3_67 = value_67
                _roots.scopes[-1].append(local_t2p_l21246_bbeed984c3_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l21236_39421c4d72_0.get()
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[12].get() if value_70._addressed & (1 << 12) else value_70._fields[12])
                _stmt_stack[-1].append(value_71)
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l21236_39421c4d72_0.get()
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = (value_74._fields[11].get() if value_74._addressed & (1 << 11) else value_74._fields[11])
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l21246_bbeed984c3_67
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                with _roots.heap.scope_context:
                    try:
                        value_79 = local_t2p_l21238_0c0dc13e56_2.get()
                        value_80 = -(1.0)
                        value_81 = -(1.0)
                        value_82 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_782_763c25e2c9(value_79, False, value_80, value_81)
                        local_t2p_l21247_dfc0e56c00_82 = _roots.bind(_Cell(value_82))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l21247_dfc0e56c00_82)
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                def value_87():
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__1c0780f4f4(state)
                    def clone():
                        return value_87()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__1c0780f4f4, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__1c0780f4f4), (state, ))
                value_88 = _roots.keep(value_87())
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_683cb9785c52.fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb(state, value_76, value_78, value_86, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = value_72.capacity
                try:
                    value_72.cells.append(_Cell(value_90))
                    value_92 = len(value_72.cells)
                    value_72.capacity = value_91 if value_92 <= value_91 else max(value_92, max(1, value_91 * 2))
                    if value_72.capacity != value_91:
                        value_72.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_program_ts_jsBrowserAddIn_c14643a233(state, local_t2p_l21248_03980d0e95_0, local_t2p_l21249_d9a307691d_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserAddIn_c14643a233"
    with state._heap.frame(state, (local_t2p_l21248_03980d0e95_0, local_t2p_l21249_d9a307691d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l21250_7eeaa0a6d0_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l21250_7eeaa0a6d0_3)
                    value_6 = value_5
                local_t2p_l21251_246a3722a8_6 = value_6
                _roots.scopes[-1].append(local_t2p_l21251_246a3722a8_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = state.global_t2p_rt_browser_program_ts_indexScripts_4_575ec554ae.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21248_03980d0e95_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l21251_246a3722a8_6
                if not isinstance(value_8, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_8.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                value_11 = _roots.keep(value_8.entries.get(id(value_9)))
                if value_11 is None:
                    value_12 = value_10
                else:
                    value_12 = value_11[1]
                value_13 = _roots.keep(value_12)
                local_t2p_l21252_e999526c43_13 = value_13
                _roots.scopes[-1].append(local_t2p_l21252_e999526c43_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l21252_e999526c43_13
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l21249_d9a307691d_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = value_16.capacity
                try:
                    value_16.cells.append(_Cell(value_17))
                    value_19 = len(value_16.cells)
                    value_16.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
                    if value_16.capacity != value_18:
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
            _stmt_stack.append([])
            try:
                value_20 = state.global_t2p_rt_browser_program_ts_indexScripts_4_575ec554ae.get()
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l21248_03980d0e95_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l21252_e999526c43_13
                if not isinstance(value_20, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_20.check(state._heap, value_21, 1, "t2p: invalid weak-table handle")
                value_20.set_entry(value_21, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60 = False
def fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60(state, local_t2p_l21253_e6a8768a07_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60"
    global _linked_fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60, unit_5f1acd6a945c, unit_978244ecfe9e, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60 = True
    with state._heap.frame(state, (local_t2p_l21253_e6a8768a07_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l21254_589f0c1b70_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l21254_589f0c1b70_2)
                    value_5 = value_4
                local_t2p_l21255_7b4a16ac4f_5 = value_5
                _roots.scopes[-1].append(local_t2p_l21255_7b4a16ac4f_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_browser_program_ts_indexScripts_4_575ec554ae.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l21253_e6a8768a07_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21255_7b4a16ac4f_5
                if not isinstance(value_7, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                value_10 = _roots.keep(value_7.entries.get(id(value_8)))
                if value_10 is None:
                    value_11 = value_9
                else:
                    value_11 = value_10[1]
                value_12 = _roots.keep(value_11)
                local_t2p_l21256_931b4727fa_12 = value_12
                _roots.scopes[-1].append(local_t2p_l21256_931b4727fa_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l21257_6ece6650b3_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_15 = local_t2p_l21257_6ece6650b3_13
                            value_16 = local_t2p_l21256_931b4727fa_12
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_15 < value_20
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = local_t2p_l21256_931b4727fa_12
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = local_t2p_l21257_6ece6650b3_13
                                    value_26 = value_25
                                    if math.isnan(value_26):
                                        value_26 = 0
                                    elif math.isinf(value_26):
                                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                    else:
                                        value_26 = int(value_26)
                                    value_27 = int(value_26) & ((1 << 64) - 1)
                                    if value_27 < 0 or value_27 >= len(value_24.cells):
                                        raise PortableFault(1, None)
                                    value_28 = value_24.cells[value_27].get()
                                    local_t2p_l21258_9df1f14aae_28 = value_28
                                    _roots.scopes[-1].append(local_t2p_l21258_9df1f14aae_28)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l21258_9df1f14aae_28
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = (value_31._fields[7].get() if value_31._addressed & (1 << 7) else value_31._fields[7])
                                    if value_32:
                                        def value_33():
                                            nonlocal local_t2p_l21257_6ece6650b3_13
                                            with _roots.heap.statement_context:
                                                value_34 = _Cell("t2p: asynchronous index scripts require a document loading policy")
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_34)
                                                _stmt_stack[-1].append(value_35)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_33()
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
                                    value_36 = local_t2p_l21258_9df1f14aae_28
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l21258_9df1f14aae_28
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_40)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_42 = local_t2p_l21257_6ece6650b3_13
                                value_43 = value_42 + 1.0
                                local_t2p_l21257_6ece6650b3_13 = value_43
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018 = False
def fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018(state, local_t2p_l21259_50192d5c3c_0, local_t2p_l21260_81c7922325_1, local_t2p_l21261_34f60a6802_2) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018 = True
    with state._heap.frame(state, (local_t2p_l21259_50192d5c3c_0, local_t2p_l21260_81c7922325_1, local_t2p_l21261_34f60a6802_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l21262_5dc23006d6_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l21262_5dc23006d6_4)
                    value_7 = value_6
                local_t2p_l21263_093476b8c7_7 = value_7
                _roots.scopes[-1].append(local_t2p_l21263_093476b8c7_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = state.global_t2p_rt_browser_program_ts_scriptResource_d3d461a589.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l21259_50192d5c3c_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l21263_093476b8c7_7
                if not isinstance(value_9, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_9.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
                value_12 = _roots.keep(value_9.entries.get(id(value_10)))
                if value_12 is None:
                    value_13 = value_11
                else:
                    value_13 = value_12[1]
                value_14 = _roots.keep(value_13)
                local_t2p_l21264_a4fd61a412_14 = value_14
                _roots.scopes[-1].append(local_t2p_l21264_a4fd61a412_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l21265_e4e0583227_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l21265_e4e0583227_15
                            value_18 = local_t2p_l21264_a4fd61a412_14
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
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l21264_a4fd61a412_14
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l21265_e4e0583227_15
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
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                                value_33 = local_t2p_l21261_34f60a6802_2.get()
                                value_34 = value_32 == value_33
                                if value_34:
                                    with _roots.heap.statement_context:
                                        value_35 = _Cell("t2p: duplicate document script URL")
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_35)
                                        _stmt_stack[-1].append(value_36)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_37 = local_t2p_l21265_e4e0583227_15
                                value_38 = value_37 + 1.0
                                local_t2p_l21265_e4e0583227_15 = value_38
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
                value_39 = local_t2p_l21261_34f60a6802_2.get()
                value_40 = value_39 == ""
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l21260_81c7922325_1.get()
                    _stmt_stack[-1].append(value_42)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = (value_43._fields[7].get() if value_43._addressed & (1 << 7) else value_43._fields[7])
                    value_41 = value_44
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_45 = _Cell("t2p: expected a synchronous linked script resource")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_45)
                        _stmt_stack[-1].append(value_46)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l21264_a4fd61a412_14
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    try:
                        value_49 = local_t2p_l21261_34f60a6802_2.get()
                        value_50 = local_t2p_l21260_81c7922325_1.get()
                        value_51 = Type_t2p_rt_browser_program_ts_ScriptResource_4080780aa6(value_49, value_50)
                        local_t2p_l21266_b343515eb0_51 = _roots.bind(_Cell(value_51))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l21266_b343515eb0_51)
                    value_54 = value_53
                value_55 = value_48.capacity
                try:
                    value_48.cells.append(_Cell(value_54))
                    value_56 = len(value_48.cells)
                    value_48.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                    if value_48.capacity != value_55:
                        value_48.owner = object()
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
                value_57 = state.global_t2p_rt_browser_program_ts_scriptResource_d3d461a589.get()
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l21259_50192d5c3c_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l21264_a4fd61a412_14
                if not isinstance(value_57, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_57.check(state._heap, value_58, 1, "t2p: invalid weak-table handle")
                value_57.set_entry(value_58, value_59)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41 = False
def fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41(state, local_t2p_l21267_cd7c87f4e5_0, local_t2p_l21268_2e91c8388a_1):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41, unit_5194114b9483, unit_63336971e538, unit_6ffdcae5cc9e
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41:
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_web.runtime.units.runtime_source import browser_window_71fa5c7de4 as unit_6ffdcae5cc9e
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41 = True
    with state._heap.frame(state, (local_t2p_l21267_cd7c87f4e5_0, local_t2p_l21268_2e91c8388a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l21269_5b785bde40_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l21269_5b785bde40_3)
                    value_6 = value_5
                local_t2p_l21270_31004545bb_6 = value_6
                _roots.scopes[-1].append(local_t2p_l21270_31004545bb_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = state.global_t2p_rt_browser_program_ts_scriptResource_d3d461a589.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21268_2e91c8388a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l21270_31004545bb_6
                if not isinstance(value_8, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_8.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                value_11 = _roots.keep(value_8.entries.get(id(value_9)))
                if value_11 is None:
                    value_12 = value_10
                else:
                    value_12 = value_11[1]
                value_13 = _roots.keep(value_12)
                local_t2p_l21271_8fc81a8f93_13 = value_13
                _roots.scopes[-1].append(local_t2p_l21271_8fc81a8f93_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l21271_8fc81a8f93_13
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = len(value_16.cells)
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                value_20 = value_19 > 0.0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l21267_cd7c87f4e5_0.get()
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l21267_cd7c87f4e5_0.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                        _stmt_stack[-1].append(value_27)
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("workspace.invalid")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd(state, value_24, value_29, value_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l21267_cd7c87f4e5_0.get()
                        _stmt_stack[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119(state, value_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l21267_cd7c87f4e5_0.get()
                        _stmt_stack[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l21267_cd7c87f4e5_0.get()
                        _stmt_stack[-1].append(value_41)
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = (value_42._fields[3].get() if value_42._addressed & (1 << 3) else value_42._fields[3])
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l21267_cd7c87f4e5_0.get()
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
                        value_50 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a(state, value_40, value_44, value_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l21267_cd7c87f4e5_0.get()
                        _stmt_stack[-1].append(value_51)
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1(state, value_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l21267_cd7c87f4e5_0.get()
                        _stmt_stack[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = (value_57._fields[10].get() if value_57._addressed & (1 << 10) else value_57._fields[10])
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764(state, value_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l21267_cd7c87f4e5_0.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310(state, value_62)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l21267_cd7c87f4e5_0.get()
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                local_t2p_l21272_ff8eda941a_68 = value_68
                _roots.scopes[-1].append(local_t2p_l21272_ff8eda941a_68)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_70 = local_t2p_l21272_ff8eda941a_68
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                value_72 = (value_71._fields[1].get() if value_71._addressed & (1 << 1) else value_71._fields[1])
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                value_74 = len(value_73.cells)
                value_75 = int(value_74) & ((1 << 64) - 1)
                value_76 = float(value_75)
                local_t2p_l21273_9b8290cbe8_76 = value_76
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_78 = _Vector([], 0)
                        local_t2p_l21274_88b317f3b2_78 = _roots.bind(_Cell(value_78))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_80 = _roots.keep(local_t2p_l21274_88b317f3b2_78)
                    value_81 = value_80
                local_t2p_l21275_5633546bbe_81 = value_81
                _roots.scopes[-1].append(local_t2p_l21275_5633546bbe_81)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_83 = _Vector([], 0)
                        local_t2p_l21276_324e048739_83 = _roots.bind(_Cell(value_83))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_85 = _roots.keep(local_t2p_l21276_324e048739_83)
                    value_86 = value_85
                local_t2p_l21277_a9b4759912_86 = value_86
                _roots.scopes[-1].append(local_t2p_l21277_a9b4759912_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l21267_cd7c87f4e5_0.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l21271_8fc81a8f93_13
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l21272_ff8eda941a_68
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l21273_9b8290cbe8_76
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l21275_5633546bbe_81
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l21277_a9b4759912_86
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                def value_100(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02(state, capture0, capture1, capture2, capture3, capture4, capture5)
                    def clone():
                        value_101 = capture0.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture1.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture2.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture3.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture4.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture5.get()
                        value_112 = _Cell(value_111)
                        return value_100(value_102, value_104, value_106, value_108, value_110, value_112)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_113 = _roots.keep(value_100(value_89, value_91, value_93, value_95, value_97, value_99))
                _roots.operands[0].append(value_113)
                return value_113
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7 = False
def fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7(state, local_t2p_l21278_af47bd8add_0) -> str:
    "Generated function: fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7"
    global _linked_fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7 = True
    with state._heap.frame(state, (local_t2p_l21278_af47bd8add_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21278_af47bd8add_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l21278_af47bd8add_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e(state, value_7)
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
                value_9 = local_t2p_l21278_af47bd8add_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_bd2038ed2e069f(value_12, _roots.operands[-1])
                value_14 = value_13 == 12
                if value_14:
                    with _roots.heap.scope_context:
                        try:
                            value_15 = local_t2p_l21278_af47bd8add_0.get()
                            if value_15.tag != 7:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                            local_t2p_l21279_21c0f94b09_18 = _roots.bind(_Cell(value_18))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l21280_234602df13_19 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_21 = local_t2p_l21280_234602df13_19
                                        value_22 = local_t2p_l21279_21c0f94b09_18.get()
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
                                        def value_29():
                                            nonlocal local_t2p_l21280_234602df13_19
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_30 = local_t2p_l21279_21c0f94b09_18.get()
                                                    if value_30 is None:
                                                        raise PortableFault(1, None)
                                                    value_31 = value_30.get()
                                                    value_32 = local_t2p_l21280_234602df13_19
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
                                                    local_t2p_l21281_cbbfe95de1_35 = value_35
                                                    _roots.scopes[-1].append(local_t2p_l21281_cbbfe95de1_35)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_37 = local_t2p_l21281_cbbfe95de1_35
                                                    if value_37 is None:
                                                        raise PortableFault(1, None)
                                                    value_38 = value_37.get()
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                                                    value_41 = value_40 == 4
                                                    value_42 = value_41
                                                    if value_41:
                                                        value_43 = local_t2p_l21281_cbbfe95de1_35
                                                        if value_43 is None:
                                                            raise PortableFault(1, None)
                                                        value_44 = value_43.get()
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                                                        _stmt_stack[-1].append(value_45)
                                                        if value_45.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_46 = value_45._read(0)
                                                        value_47 = value_46 == "message"
                                                        value_42 = value_47
                                                    value_48 = value_42
                                                    if value_42:
                                                        value_49 = local_t2p_l21281_cbbfe95de1_35
                                                        if value_49 is None:
                                                            raise PortableFault(1, None)
                                                        value_50 = value_49.get()
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = (value_50._fields[4].get() if value_50._addressed & (1 << 4) else value_50._fields[4])
                                                        value_52 = not (value_51)
                                                        value_48 = value_52
                                                    value_53 = value_48
                                                    if value_48:
                                                        value_54 = local_t2p_l21281_cbbfe95de1_35
                                                        if value_54 is None:
                                                            raise PortableFault(1, None)
                                                        value_55 = value_54.get()
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = _storage._read_tag_722c8d56560652(value_56, _roots.operands[-1])
                                                        value_58 = value_57 == 4
                                                        value_53 = value_58
                                                    if value_53:
                                                        with _roots.heap.statement_context:
                                                            value_59 = local_t2p_l21281_cbbfe95de1_35
                                                            if value_59 is None:
                                                                raise PortableFault(1, None)
                                                            value_60 = value_59.get()
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                                                            _stmt_stack[-1].append(value_61)
                                                            if value_61.tag != 4:
                                                                raise PortableFault(1, None)
                                                            value_62 = value_61._read(0)
                                                            value_63 = "Error: " + value_62
                                                            return (value_63,)
                                                    else:
                                                        pass
                                        _forwarded = value_29()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_64():
                                            nonlocal local_t2p_l21280_234602df13_19
                                            try:
                                                value_65 = local_t2p_l21280_234602df13_19
                                                value_66 = value_65 + 1.0
                                                local_t2p_l21280_234602df13_19 = value_66
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_64()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            return "Error"
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            try:
                return "[object]"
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a = False
def fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a(state):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a, unit_232313f05355, unit_7b3fe7ddb961, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("browser console")
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Cell("error")
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l21282_e13cb88b41_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l21282_e13cb88b41_5)
                    value_8 = value_7
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_2, value_3, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l21283_5c4eb955fb_11 = value_11
                _roots.scopes[-1].append(local_t2p_l21283_5c4eb955fb_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l21283_5c4eb955fb_11
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("error")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("error")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                def value_19():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_19()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9), (state, ))
                value_20 = _roots.keep(value_19())
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_17, value_18, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, value_16, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l21283_5c4eb955fb_11
                value_26 = _storage._copy_722c8d56560652(value_25, False)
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

_linked_fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f = False
def fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f(state, local_t2p_l21284_20c49e4f6b_0):
    "Generated function: fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f"
    global _linked_fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f, unit_7687066f878b, unit_978244ecfe9e, unit_cda52676dcd1
    if not _linked_fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f:
        from pcc_js.runtime.units.runtime_source import standard_globals_36d2477e07 as unit_7687066f878b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import node_web_crypto_59afb58d5e as unit_cda52676dcd1
        _linked_fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f = True
    with state._heap.frame(state, (local_t2p_l21284_20c49e4f6b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21284_20c49e4f6b_0.get()
                value_3 = value_2 == "console"
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a(state)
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
                value_5 = local_t2p_l21284_20c49e4f6b_0.get()
                value_6 = value_5 == "URL"
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518(state)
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
                value_8 = local_t2p_l21284_20c49e4f6b_0.get()
                value_9 = value_8 == "DataView"
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f(state)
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
                value_11 = local_t2p_l21284_20c49e4f6b_0.get()
                value_12 = value_11 == "Uint8Array"
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = unit_cda52676dcd1.fn_t2p_rt_node_web_crypto_ts_jsNodeUint8Arr_1a7deb9ec8(state)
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
                value_14 = local_t2p_l21284_20c49e4f6b_0.get()
                value_15 = value_14 == "Int32Array"
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l21284_20c49e4f6b_0.get()
                    value_18 = value_17 == "Uint32Array"
                    value_16 = value_18
                value_19 = value_16
                if not value_16:
                    value_20 = local_t2p_l21284_20c49e4f6b_0.get()
                    value_21 = value_20 == "Float64Array"
                    value_19 = value_21
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l21284_20c49e4f6b_0.get()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_cda52676dcd1.fn_t2p_rt_node_web_crypto_ts_jsNodeWideArra_4a9159dd55(state, value_23)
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
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l21284_20c49e4f6b_0.get()
                value_26 = value_25 == "ArrayBuffer"
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell(False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_cda52676dcd1.fn_t2p_rt_node_web_crypto_ts_jsNodeBufferCl_2da0db9a83(state, value_27)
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
                value_29 = local_t2p_l21284_20c49e4f6b_0.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l21285_8bf37e662f_31 = value_31
                _roots.scopes[-1].append(local_t2p_l21285_8bf37e662f_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l21285_8bf37e662f_31
                value_34 = _storage._read_tag_722c8d56560652(value_33, _roots.operands[-1])
                value_35 = value_34 == 0
                if value_35:
                    value_37 = local_t2p_l21284_20c49e4f6b_0.get()
                    value_38 = "t2p: source browser global needs its original provider: " + value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_36 = value_40
                else:
                    value_41 = local_t2p_l21285_8bf37e662f_31
                    value_42 = _storage._copy_722c8d56560652(value_41, False)
                    _stmt_stack[-1].append(value_42)
                    value_36 = value_42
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

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_30342e36f3(state, local_t2p_l21286_ab2147d425_0, local_t2p_l21287_c0c9587b19_1, local_t2p_l21288_4939c57dce_2, local_t2p_l21289_0b07d490ee_3):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_30342e36f3"
    with state._heap.frame(state, (local_t2p_l21286_ab2147d425_0, local_t2p_l21287_c0c9587b19_1, local_t2p_l21288_4939c57dce_2, local_t2p_l21289_0b07d490ee_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21286_ab2147d425_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l21287_c0c9587b19_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l21288_4939c57dce_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l21289_0b07d490ee_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__fc2d3cb3f0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_14()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__fc2d3cb3f0, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__fc2d3cb3f0), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_browser_program_ts_jsBrowserProgr_f0faf70be2(state, value_7, value_9, value_11, value_13, value_16)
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

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_f0faf70be2(state, local_t2p_l21290_506ef9d73e_0, local_t2p_l21291_7cd5354a2d_1, local_t2p_l21292_9f361b18cc_2, local_t2p_l21293_4881536a95_3, local_t2p_l21294_580b3e6562_4):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_f0faf70be2"
    with state._heap.frame(state, (local_t2p_l21290_506ef9d73e_0, local_t2p_l21291_7cd5354a2d_1, local_t2p_l21292_9f361b18cc_2, local_t2p_l21293_4881536a95_3, local_t2p_l21294_580b3e6562_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l21290_506ef9d73e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21291_7cd5354a2d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l21292_9f361b18cc_2.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l21293_4881536a95_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l21294_580b3e6562_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__6242ef5e56(state, _Cell(argument0))
                    def clone():
                        return value_17()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__6242ef5e56, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__6242ef5e56), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b(state, value_8, value_10, value_12, value_14, value_16, value_19)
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b(state, local_t2p_l21295_93a67fbbb1_0, local_t2p_l21296_5b967c2834_1, local_t2p_l21297_9300741c50_2, local_t2p_l21298_767382da95_3, local_t2p_l21299_6ff90d4fa0_4, local_t2p_l21300_c981a33379_5):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b, unit_09f79c5009ca, unit_0f728021a670, unit_1724ceb56ad6, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_0 as unit_0f728021a670
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b = True
    with state._heap.frame(state, (local_t2p_l21295_93a67fbbb1_0, local_t2p_l21296_5b967c2834_1, local_t2p_l21297_9300741c50_2, local_t2p_l21298_767382da95_3, local_t2p_l21299_6ff90d4fa0_4, local_t2p_l21300_c981a33379_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l21295_93a67fbbb1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l21298_767382da95_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83(state, value_9, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l21301_07f3187e45_15 = value_15
                _roots.scopes[-1].append(local_t2p_l21301_07f3187e45_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l21301_07f3187e45_15
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                local_t2p_l21302_ac97d4bfd2_22 = value_22
                _roots.scopes[-1].append(local_t2p_l21302_ac97d4bfd2_22)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l21301_07f3187e45_15
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l21297_9300741c50_2.get()
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_jsBrows_4458e987b0(state, value_25, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l21303_56649729da_28 = value_28
                _roots.scopes[-1].append(local_t2p_l21303_56649729da_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = None
                try:
                    value_32 = local_t2p_l21301_07f3187e45_15
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    value_31 = value_35
                except PortableFault as value_36:
                    value_30 = value_36
                    value_31 = None
                value_37 = local_t2p_l21299_6ff90d4fa0_4.get()
                if value_30 is not None:
                    raise value_30
                value_31._cell(1).value = value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = None
                try:
                    value_40 = local_t2p_l21301_07f3187e45_15
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
                    _stmt_stack[-1].append(value_42)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_39 = value_43
                except PortableFault as value_44:
                    value_38 = value_44
                    value_39 = None
                value_45 = local_t2p_l21302_ac97d4bfd2_22
                value_46 = _storage._copy_722c8d56560652(value_45, False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94(state, capture0, _Cell(argument1))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_722c8d56560652(value_49, True)
                        value_51 = _Cell(value_50)
                        return value_48(value_51)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94), (state, capture0,))
                value_52 = _roots.keep(value_48(value_47))
                if value_38 is not None:
                    raise value_38
                value_39._cell(6).value = value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l21300_c981a33379_5.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l21301_07f3187e45_15
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_55.invoke(value_56)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_58 = local_t2p_l21301_07f3187e45_15
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l21296_5b967c2834_1.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l21297_9300741c50_2.get()
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9(state, value_59, value_61, value_63)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l21301_07f3187e45_15
                                if value_65 is None:
                                    raise PortableFault(1, None)
                                value_66 = value_65.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = (value_66._fields[11].get() if value_66._addressed & (1 << 11) else value_66._fields[11])
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = local_t2p_l21301_07f3187e45_15
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = (value_70._fields[11].get() if value_70._addressed & (1 << 11) else value_70._fields[11])
                                _stmt_stack[-1].append(value_71)
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = (value_72._fields[6].get() if value_72._addressed & (1 << 6) else value_72._fields[6])
                                _stmt_stack[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.invoke()
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0(state, value_68, value_75)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l21302_ac97d4bfd2_22
                                value_78 = _storage._copy_722c8d56560652(value_77, False)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l21296_5b967c2834_1.get()
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                def value_82(capture0):
                                    def invoke():
                                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb(state, capture0)
                                    def clone():
                                        value_83 = capture0.get()
                                        value_84 = _Cell(value_83)
                                        return value_82(value_84)
                                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb), (state, capture0,))
                                value_85 = _roots.keep(value_82(value_81))
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsWithBrowserGlobal_26_c402595b91(state, value_79, value_86)
                                _stmt_stack[-1].append(value_87)
                                local_t2p_l21304_4d637f4783_87 = value_87
                                _roots.scopes[-1].append(local_t2p_l21304_4d637f4783_87)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_89 = local_t2p_l21301_07f3187e45_15
                                        value_90 = local_t2p_l21303_56649729da_28
                                        value_91 = local_t2p_l21304_4d637f4783_87
                                        value_92 = _storage._copy_722c8d56560652(value_91, False)
                                        value_93 = Type_t2p_rt_browser_program_ts_JsBrowserProgr_d0f13ed9fb(value_89, value_90, value_92)
                                        local_t2p_l21305_1e0895ad2d_93 = _roots.bind(_Cell(value_93))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_95 = _roots.keep(local_t2p_l21305_1e0895ad2d_93)
                                    value_96 = value_95
                                raise _Return(value_96)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_54:
                        if value_54.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l21306_e4b21473f2_96 = _roots.bind(_Cell(value_54.value))
                                _stmt_stack.append([])
                                try:
                                    value_98 = local_t2p_l21301_07f3187e45_15
                                    if value_98 is None:
                                        raise PortableFault(1, None)
                                    value_99 = value_98.get()
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = (value_99._fields[16].get() if value_99._addressed & (1 << 16) else value_99._fields[16])
                                    _stmt_stack[-1].append(value_100)
                                    if value_100 is None:
                                        raise PortableFault(1, None)
                                    value_101 = value_100.invoke()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l21306_e4b21473f2_96.get()
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _storage._copy_722c8d56560652(value_102, False)
                                    _stmt_stack[-1].append(value_103)
                                    raise _Thrown("_exception_722c8d56560652", value_103, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_54:
                    value_53 = value_54
                if not isinstance(value_53, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_53):
                            pass
                    except BaseException as value_54:
                        value_53 = value_54
                if value_53 is not None:
                    raise value_53
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_a774da3b03(state, local_t2p_l21307_c0aadc37f3_0, local_t2p_l21308_836687ee00_1, local_t2p_l21309_d1ca077247_2):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_a774da3b03"
    with state._heap.frame(state, (local_t2p_l21307_c0aadc37f3_0, local_t2p_l21308_836687ee00_1, local_t2p_l21309_d1ca077247_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21307_c0aadc37f3_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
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
                value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l21307_c0aadc37f3_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l21308_836687ee00_1.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l21309_d1ca077247_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932(state, capture0, capture1, capture2)
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture2.get()
                        value_23 = _Cell(value_22)
                        return value_17(value_19, value_21, value_23)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932), (state, capture0, capture1, capture2,))
                value_24 = _roots.keep(value_17(value_12, value_14, value_16))
                if value_10 is None:
                    raise PortableFault(1, None)
                value_25 = value_10.invoke(value_24)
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d(state, local_t2p_l21310_a9308b41fe_0, local_t2p_l21311_41df6932ca_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d, unit_4e0e3de72375
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d:
        from pcc_web.runtime.units.runtime_source import browser_media_c10fec1b50 as unit_4e0e3de72375
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d = True
    with state._heap.frame(state, (local_t2p_l21310_a9308b41fe_0, local_t2p_l21311_41df6932ca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l21312_1fd012f656_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l21312_1fd012f656_2
                            value_5 = local_t2p_l21310_a9308b41fe_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[12].get() if value_8._addressed & (1 << 12) else value_8._fields[12])
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_4 < value_13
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
                                value_16 = None
                                try:
                                    value_18 = local_t2p_l21310_a9308b41fe_0.get()
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    value_22 = (value_21._fields[12].get() if value_21._addressed & (1 << 12) else value_21._fields[12])
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = local_t2p_l21312_1fd012f656_2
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
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    value_17 = value_30
                                except PortableFault as value_31:
                                    value_16 = value_31
                                    value_17 = None
                                value_32 = local_t2p_l21311_41df6932ca_1.get()
                                if value_16 is not None:
                                    raise value_16
                                value_17._cell(0).value = value_32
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
                                value_33 = local_t2p_l21312_1fd012f656_2
                                value_34 = value_33 + 1.0
                                local_t2p_l21312_1fd012f656_2 = value_34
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
                value_35 = local_t2p_l21310_a9308b41fe_0.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l21311_41df6932ca_1.get()
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_4e0e3de72375.fn_t2p_rt_browser_media_ts_jsBrowserMediaSe_f31dcc7f03(state, value_38, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l21310_a9308b41fe_0.get()
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_4e0e3de72375.fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98(state, value_45)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_d4c15a97a0 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_d4c15a97a0(state, local_t2p_l21313_e8bf979e42_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_d4c15a97a0"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_d4c15a97a0, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_d4c15a97a0:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_d4c15a97a0 = True
    with state._heap.frame(state, (local_t2p_l21313_e8bf979e42_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21313_e8bf979e42_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("Event")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("pagehide")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_7, value_8, value_9, value_10, value_11, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l21314_f04a50d606_14 = value_14
                _roots.scopes[-1].append(local_t2p_l21314_f04a50d606_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l21313_e8bf979e42_0.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l21313_e8bf979e42_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l21314_f04a50d606_14
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d(state, capture0, capture1)
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                if value_22 is None:
                    raise PortableFault(1, None)
                value_33 = value_22.invoke(value_32)
                _stmt_stack[-1].append(value_33)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_a0f84c58be(state, local_t2p_l21315_98e5581e45_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_a0f84c58be"
    with state._heap.frame(state, (local_t2p_l21315_98e5581e45_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21315_98e5581e45_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[16].get() if value_5._addressed & (1 << 16) else value_5._fields[16])
                _stmt_stack[-1].append(value_6)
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b(state, local_t2p_l21316_4e0c5e0ae6_0) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b, unit_e90ebee151f7
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b:
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b = True
    with state._heap.frame(state, (local_t2p_l21316_4e0c5e0ae6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21316_4e0c5e0ae6_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_jsBrowserPortsRu_aeef11498f(state, value_7)
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l21316_4e0c5e0ae6_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = fn_t2p_rt_browser_program_ts_documentRespon_c3c5ae6ec8(state, value_13)
                    value_9 = value_14
                value_15 = value_9
                if not value_9:
                    value_16 = local_t2p_l21316_4e0c5e0ae6_0.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7(state, value_19)
                    value_15 = value_20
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316(state, local_t2p_l21317_747245a57a_0) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316, unit_58fc1b143dd3
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316:
        from pcc_web.runtime.units.runtime_source import browser_images_7984f087ec as unit_58fc1b143dd3
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316 = True
    with state._heap.frame(state, (local_t2p_l21317_747245a57a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21317_747245a57a_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[7].get() if value_5._addressed & (1 << 7) else value_5._fields[7])
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImageT_37c0040d85(state, value_7)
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

_linked_fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab = False
def fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab(state, local_t2p_l21318_31fce2c1c6_0, local_t2p_l21319_2194089780_1, local_t2p_l21320_fbab31b07a_2):
    "Generated function: fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab"
    global _linked_fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab, unit_244ecdbd82c0, unit_7449eb4eecac, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab:
        from pcc_node_runtime.runtime.units.runtime_source import node_http_location_984addf571 as unit_244ecdbd82c0
        from pcc_node_runtime.runtime.units.runtime_source import node_file_location_ca40e09c15 as unit_7449eb4eecac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab = True
    with state._heap.frame(state, (local_t2p_l21318_31fce2c1c6_0, local_t2p_l21319_2194089780_1, local_t2p_l21320_fbab31b07a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21319_2194089780_1.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l21321_cdd3041ae3_7 = value_7
                _roots.scopes[-1].append(local_t2p_l21321_cdd3041ae3_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l21320_fbab31b07a_2.get()
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l21321_cdd3041ae3_7
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                    value_14 = value_13 == ""
                    value_10 = value_14
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Failed to construct 'URL': Invalid base URL")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15)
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
                value_17 = local_t2p_l21318_31fce2c1c6_0.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l21322_1e987c39f1_20 = value_20
                _roots.scopes[-1].append(local_t2p_l21322_1e987c39f1_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l21322_1e987c39f1_20
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l21320_fbab31b07a_2.get()
                    value_27 = not (value_26)
                    value_25 = value_27
                if value_25:
                    try:
                        value_28 = local_t2p_l21322_1e987c39f1_20
                        _roots.operands[0].append(value_28)
                        return value_28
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
                value_29 = local_t2p_l21321_cdd3041ae3_7
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
                value_32 = value_31 != ""
                value_33 = value_32
                if not value_32:
                    value_34 = local_t2p_l21321_cdd3041ae3_7
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = (value_35._fields[7].get() if value_35._addressed & (1 << 7) else value_35._fields[7])
                    value_37 = value_36 != ""
                    value_33 = value_37
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_38 = _Cell("t2p: credential-bearing browser base is not selected")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_38)
                        _stmt_stack[-1].append(value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l21318_31fce2c1c6_0.get()
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_7449eb4eecac.fn_t2p_rt_node_file_location_ts_urlInputUni_a4d770f6da(state, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l21323_3dd2243326_42 = value_42
                _roots.scopes[-1].append(local_t2p_l21323_3dd2243326_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l21323_3dd2243326_42
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = 0.0
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                value_48 = local_t2p_l21323_3dd2243326_42
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = len(value_49.cells)
                value_51 = int(value_50) & ((1 << 64) - 1)
                value_52 = float(value_51)
                value_53 = value_52
                if math.isnan(value_53):
                    value_53 = 0
                elif math.isinf(value_53):
                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                else:
                    value_53 = int(value_53)
                value_54 = int(value_53) & ((1 << 64) - 1)
                if value_47 < 0 or value_54 < value_47 or value_54 > len(value_45.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_55 = _roots.keep(bytearray())
                for value_56 in range(value_47, value_54):
                    value_57 = _roots.keep(value_45.cells[value_56].get())
                    if not (0 <= value_57 <= 65535) or int(value_57) != value_57:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_58 = int(value_57)
                    value_55.append(value_58 & 255)
                    value_55.append(value_58 >> 8)
                try:
                    value_59 = value_55.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                local_t2p_l21324_ab0e2378ff_59 = value_59
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l21323_3dd2243326_42
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _stmt_stack[-1].append(value_62)
                value_63 = len(value_62.cells)
                value_64 = int(value_63) & ((1 << 64) - 1)
                value_65 = float(value_64)
                value_66 = value_65 == 0.0
                if value_66:
                    value_68 = -(1.0)
                    value_67 = value_68
                else:
                    value_69 = local_t2p_l21323_3dd2243326_42
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69.get()
                    _stmt_stack[-1].append(value_70)
                    value_71 = 0.0
                    if math.isnan(value_71):
                        value_71 = 0
                    elif math.isinf(value_71):
                        value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                    else:
                        value_71 = int(value_71)
                    value_72 = int(value_71) & ((1 << 64) - 1)
                    if value_72 < 0 or value_72 >= len(value_70.cells):
                        raise PortableFault(1, None)
                    value_73 = value_70.cells[value_72].get()
                    value_67 = value_73
                local_t2p_l21325_2a42f18e3f_73 = value_67
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l21325_2a42f18e3f_73
                value_76 = value_75 == 47.0
                value_77 = value_76
                if not value_76:
                    value_78 = local_t2p_l21325_2a42f18e3f_73
                    value_79 = value_78 == 92.0
                    value_77 = value_79
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l21323_3dd2243326_42
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = len(value_81.cells)
                        value_83 = int(value_82) & ((1 << 64) - 1)
                        value_84 = float(value_83)
                        value_85 = value_84 > 1.0
                        value_86 = value_85
                        if value_85:
                            value_87 = local_t2p_l21323_3dd2243326_42
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = 1.0
                            if math.isnan(value_89):
                                value_89 = 0
                            elif math.isinf(value_89):
                                value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                            else:
                                value_89 = int(value_89)
                            value_90 = int(value_89) & ((1 << 64) - 1)
                            if value_90 < 0 or value_90 >= len(value_88.cells):
                                raise PortableFault(1, None)
                            value_91 = value_88.cells[value_90].get()
                            value_92 = value_91 == 47.0
                            value_93 = value_92
                            if not value_92:
                                value_94 = local_t2p_l21323_3dd2243326_42
                                if value_94 is None:
                                    raise PortableFault(1, None)
                                value_95 = value_94.get()
                                _stmt_stack[-1].append(value_95)
                                value_96 = 1.0
                                if math.isnan(value_96):
                                    value_96 = 0
                                elif math.isinf(value_96):
                                    value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                                else:
                                    value_96 = int(value_96)
                                value_97 = int(value_96) & ((1 << 64) - 1)
                                if value_97 < 0 or value_97 >= len(value_95.cells):
                                    raise PortableFault(1, None)
                                value_98 = value_95.cells[value_97].get()
                                value_99 = value_98 == 92.0
                                value_93 = value_99
                            value_86 = value_93
                        if value_86:
                            _stmt_stack.append([])
                            try:
                                value_100 = local_t2p_l21321_cdd3041ae3_7
                                if value_100 is None:
                                    raise PortableFault(1, None)
                                value_101 = value_100.get()
                                _stmt_stack[-1].append(value_101)
                                value_102 = (value_101._fields[2].get() if value_101._addressed & (1 << 2) else value_101._fields[2])
                                value_103 = local_t2p_l21324_ab0e2378ff_59
                                value_104 = value_102 + value_103
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(True)
                                _stmt_stack[-1].append(value_106)
                                value_107 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_105, value_106)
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
                        value_108 = local_t2p_l21321_cdd3041ae3_7
                        if value_108 is None:
                            raise PortableFault(1, None)
                        value_109 = value_108.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = (value_109._fields[11].get() if value_109._addressed & (1 << 11) else value_109._fields[11])
                        value_111 = local_t2p_l21324_ab0e2378ff_59
                        value_112 = value_110 + value_111
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(True)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_113, value_114)
                        _stmt_stack[-1].append(value_115)
                        _roots.operands[0].append(value_115)
                        return value_115
                    except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l21323_3dd2243326_42
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                _stmt_stack[-1].append(value_117)
                value_118 = len(value_117.cells)
                value_119 = int(value_118) & ((1 << 64) - 1)
                value_120 = float(value_119)
                value_121 = value_120 == 0.0
                value_122 = value_121
                if not value_121:
                    value_123 = local_t2p_l21325_2a42f18e3f_73
                    value_124 = value_123 == 35.0
                    value_122 = value_124
                if value_122:
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l21321_cdd3041ae3_7
                        if value_125 is None:
                            raise PortableFault(1, None)
                        value_126 = value_125.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = (value_126._fields[11].get() if value_126._addressed & (1 << 11) else value_126._fields[11])
                        value_128 = local_t2p_l21321_cdd3041ae3_7
                        if value_128 is None:
                            raise PortableFault(1, None)
                        value_129 = value_128.get()
                        _stmt_stack[-1].append(value_129)
                        value_130 = (value_129._fields[8].get() if value_129._addressed & (1 << 8) else value_129._fields[8])
                        value_131 = value_127 + value_130
                        value_132 = local_t2p_l21321_cdd3041ae3_7
                        if value_132 is None:
                            raise PortableFault(1, None)
                        value_133 = value_132.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = (value_133._fields[9].get() if value_133._addressed & (1 << 9) else value_133._fields[9])
                        value_135 = value_131 + value_134
                        value_136 = local_t2p_l21324_ab0e2378ff_59
                        value_137 = value_135 + value_136
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(True)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_138, value_139)
                        _stmt_stack[-1].append(value_140)
                        _roots.operands[0].append(value_140)
                        return value_140
                    except (_Return, _Thrown) as _stmt_error:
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
                value_141 = local_t2p_l21325_2a42f18e3f_73
                value_142 = value_141 == 63.0
                if value_142:
                    _stmt_stack.append([])
                    try:
                        value_143 = local_t2p_l21321_cdd3041ae3_7
                        if value_143 is None:
                            raise PortableFault(1, None)
                        value_144 = value_143.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = (value_144._fields[11].get() if value_144._addressed & (1 << 11) else value_144._fields[11])
                        value_146 = local_t2p_l21321_cdd3041ae3_7
                        if value_146 is None:
                            raise PortableFault(1, None)
                        value_147 = value_146.get()
                        _stmt_stack[-1].append(value_147)
                        value_148 = (value_147._fields[8].get() if value_147._addressed & (1 << 8) else value_147._fields[8])
                        value_149 = value_145 + value_148
                        value_150 = local_t2p_l21324_ab0e2378ff_59
                        value_151 = value_149 + value_150
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(True)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_152, value_153)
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
                try:
                    local_t2p_l21326_15645a6039_154 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_156 = local_t2p_l21326_15645a6039_154
                            value_157 = local_t2p_l21323_3dd2243326_42
                            if value_157 is None:
                                raise PortableFault(1, None)
                            value_158 = value_157.get()
                            value_159 = len(value_158.cells)
                            value_160 = int(value_159) & ((1 << 64) - 1)
                            value_161 = float(value_160)
                            value_162 = value_156 < value_161
                            value_163 = value_162
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_163:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_164 = local_t2p_l21323_3dd2243326_42
                                if value_164 is None:
                                    raise PortableFault(1, None)
                                value_165 = value_164.get()
                                _stmt_stack[-1].append(value_165)
                                value_166 = local_t2p_l21326_15645a6039_154
                                value_167 = value_166
                                if math.isnan(value_167):
                                    value_167 = 0
                                elif math.isinf(value_167):
                                    value_167 = ((1 << 64) - 1) if value_167 > 0 else 0
                                else:
                                    value_167 = int(value_167)
                                value_168 = int(value_167) & ((1 << 64) - 1)
                                if value_168 < 0 or value_168 >= len(value_165.cells):
                                    raise PortableFault(1, None)
                                value_169 = value_165.cells[value_168].get()
                                value_170 = value_169 == 47.0
                                value_171 = value_170
                                if not value_170:
                                    value_172 = local_t2p_l21323_3dd2243326_42
                                    if value_172 is None:
                                        raise PortableFault(1, None)
                                    value_173 = value_172.get()
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = local_t2p_l21326_15645a6039_154
                                    value_175 = value_174
                                    if math.isnan(value_175):
                                        value_175 = 0
                                    elif math.isinf(value_175):
                                        value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
                                    else:
                                        value_175 = int(value_175)
                                    value_176 = int(value_175) & ((1 << 64) - 1)
                                    if value_176 < 0 or value_176 >= len(value_173.cells):
                                        raise PortableFault(1, None)
                                    value_177 = value_173.cells[value_176].get()
                                    value_178 = value_177 == 92.0
                                    value_171 = value_178
                                value_179 = value_171
                                if not value_171:
                                    value_180 = local_t2p_l21323_3dd2243326_42
                                    if value_180 is None:
                                        raise PortableFault(1, None)
                                    value_181 = value_180.get()
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = local_t2p_l21326_15645a6039_154
                                    value_183 = value_182
                                    if math.isnan(value_183):
                                        value_183 = 0
                                    elif math.isinf(value_183):
                                        value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                                    else:
                                        value_183 = int(value_183)
                                    value_184 = int(value_183) & ((1 << 64) - 1)
                                    if value_184 < 0 or value_184 >= len(value_181.cells):
                                        raise PortableFault(1, None)
                                    value_185 = value_181.cells[value_184].get()
                                    value_186 = value_185 == 35.0
                                    value_179 = value_186
                                value_187 = value_179
                                if not value_179:
                                    value_188 = local_t2p_l21323_3dd2243326_42
                                    if value_188 is None:
                                        raise PortableFault(1, None)
                                    value_189 = value_188.get()
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = local_t2p_l21326_15645a6039_154
                                    value_191 = value_190
                                    if math.isnan(value_191):
                                        value_191 = 0
                                    elif math.isinf(value_191):
                                        value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                                    else:
                                        value_191 = int(value_191)
                                    value_192 = int(value_191) & ((1 << 64) - 1)
                                    if value_192 < 0 or value_192 >= len(value_189.cells):
                                        raise PortableFault(1, None)
                                    value_193 = value_189.cells[value_192].get()
                                    value_194 = value_193 == 63.0
                                    value_187 = value_194
                                if value_187:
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
                            _stmt_stack.append([])
                            try:
                                value_195 = local_t2p_l21323_3dd2243326_42
                                if value_195 is None:
                                    raise PortableFault(1, None)
                                value_196 = value_195.get()
                                _stmt_stack[-1].append(value_196)
                                value_197 = local_t2p_l21326_15645a6039_154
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
                                value_201 = value_200 == 58.0
                                if value_201:
                                    with _roots.heap.statement_context:
                                        value_202 = _Cell("t2p: non-network URL scheme needs its own parser")
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_202)
                                        _stmt_stack[-1].append(value_203)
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
                                value_204 = local_t2p_l21326_15645a6039_154
                                value_205 = value_204 + 1.0
                                local_t2p_l21326_15645a6039_154 = value_205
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
                        value_206 = local_t2p_l21321_cdd3041ae3_7
                        if value_206 is None:
                            raise PortableFault(1, None)
                        value_207 = value_206.get()
                        value_208 = (value_207._fields[8].get() if value_207._addressed & (1 << 8) else value_207._fields[8])
                        value_209 = value_208.encode('utf-16-le')
                        def value_210(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_211 = value_210(value_209)
                        local_t2p_l21327_4271e703fc_211 = _roots.bind(_Cell(value_211))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_213 = _roots.keep(local_t2p_l21327_4271e703fc_211)
                    value_214 = value_213
                local_t2p_l21328_bd256c424d_214 = value_214
                _roots.scopes[-1].append(local_t2p_l21328_bd256c424d_214)
            except (_Return, _Thrown) as _stmt_error:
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
                value_216 = local_t2p_l21328_bd256c424d_214
                if value_216 is None:
                    raise PortableFault(1, None)
                value_217 = value_216.get()
                value_218 = len(value_217.cells)
                value_219 = int(value_218) & ((1 << 64) - 1)
                value_220 = float(value_219)
                local_t2p_l21329_5d27b77184_220 = value_220
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_222 = local_t2p_l21329_5d27b77184_220
                        value_223 = value_222 > 0.0
                        value_224 = value_223
                        if value_223:
                            value_225 = local_t2p_l21328_bd256c424d_214
                            if value_225 is None:
                                raise PortableFault(1, None)
                            value_226 = value_225.get()
                            value_227 = local_t2p_l21329_5d27b77184_220
                            value_228 = value_227 - 1.0
                            value_229 = value_228
                            if math.isnan(value_229):
                                value_229 = 0
                            elif math.isinf(value_229):
                                value_229 = ((1 << 64) - 1) if value_229 > 0 else 0
                            else:
                                value_229 = int(value_229)
                            value_230 = int(value_229) & ((1 << 64) - 1)
                            if value_230 < 0 or value_230 >= len(value_226.cells):
                                raise PortableFault(1, None)
                            value_231 = value_226.cells[value_230].get()
                            value_232 = value_231 != 47.0
                            value_224 = value_232
                        value_233 = value_224
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_233:
                        break
                    try:
                        try:
                            value_234 = local_t2p_l21329_5d27b77184_220
                            value_235 = value_234 - 1.0
                            local_t2p_l21329_5d27b77184_220 = value_235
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
                value_236 = local_t2p_l21321_cdd3041ae3_7
                if value_236 is None:
                    raise PortableFault(1, None)
                value_237 = value_236.get()
                _stmt_stack[-1].append(value_237)
                value_238 = (value_237._fields[11].get() if value_237._addressed & (1 << 11) else value_237._fields[11])
                value_239 = local_t2p_l21328_bd256c424d_214
                if value_239 is None:
                    raise PortableFault(1, None)
                value_240 = value_239.get()
                _stmt_stack[-1].append(value_240)
                value_241 = 0.0
                if math.isnan(value_241):
                    value_241 = 0
                elif math.isinf(value_241):
                    value_241 = ((1 << 64) - 1) if value_241 > 0 else 0
                else:
                    value_241 = int(value_241)
                value_242 = int(value_241) & ((1 << 64) - 1)
                value_243 = local_t2p_l21329_5d27b77184_220
                value_244 = value_243
                if math.isnan(value_244):
                    value_244 = 0
                elif math.isinf(value_244):
                    value_244 = ((1 << 64) - 1) if value_244 > 0 else 0
                else:
                    value_244 = int(value_244)
                value_245 = int(value_244) & ((1 << 64) - 1)
                if value_242 < 0 or value_245 < value_242 or value_245 > len(value_240.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_246 = _roots.keep(bytearray())
                for value_247 in range(value_242, value_245):
                    value_248 = _roots.keep(value_240.cells[value_247].get())
                    if not (0 <= value_248 <= 65535) or int(value_248) != value_248:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_249 = int(value_248)
                    value_246.append(value_249 & 255)
                    value_246.append(value_249 >> 8)
                try:
                    value_250 = value_246.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_251 = value_238 + value_250
                value_252 = local_t2p_l21324_ab0e2378ff_59
                value_253 = value_251 + value_252
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(True)
                _stmt_stack[-1].append(value_255)
                value_256 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_254, value_255)
                _stmt_stack[-1].append(value_256)
                _roots.operands[0].append(value_256)
                return value_256
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518 = False
def fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518(state):
    "Generated function: fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518"
    global _linked_fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l21330_091672041f_1 = value_1
                _roots.scopes[-1].append(local_t2p_l21330_091672041f_1)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
                value_7 = _Cell("URL.prototype")
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Cell("searchParams")
                        value_9 = _Vector([value_8], 1)
                        local_t2p_l21331_7a5810d91a_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l21331_7a5810d91a_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_6, value_7, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l21332_4d2c8c9121_14 = value_14
                _roots.scopes[-1].append(local_t2p_l21332_4d2c8c9121_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("URL")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                def value_18():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_18()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534), (state, ))
                value_19 = _roots.keep(value_18())
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l21330_091672041f_1
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _Cell(value_24)
                        return value_23(value_25)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289), (state, capture0,))
                value_26 = _roots.keep(value_23(value_22))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("function URL() { [native code] }")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_16, value_17, value_20, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l21333_91a19a920c_29 = value_29
                _roots.scopes[-1].append(local_t2p_l21333_91a19a920c_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l21333_91a19a920c_29
                value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                value_33 = value_32 != 7
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l21332_4d2c8c9121_14
                    value_36 = _storage._read_tag_722c8d56560652(value_35, _roots.operands[-1])
                    value_37 = value_36 != 7
                    value_34 = value_37
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_38 = _Cell("t2p: missing URL prototype")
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
                value_40 = local_t2p_l21333_91a19a920c_29
                if value_40.tag != 7:
                    raise PortableFault(1, None)
                value_41 = value_40._read(0)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("prototype")
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l21332_4d2c8c9121_14
                value_45 = _storage._copy_722c8d56560652(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(False)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_42, value_43, value_46, value_47, value_48, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l21332_4d2c8c9121_14
                if value_51.tag != 7:
                    raise PortableFault(1, None)
                value_52 = value_51._read(0)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("constructor")
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l21333_91a19a920c_29
                value_56 = _storage._copy_722c8d56560652(value_55, False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(False)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_53, value_54, value_57, value_58, value_59, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l21332_4d2c8c9121_14
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_65 = _Cell("toStringTag")
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("toPrimitive")
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _roots.keep(_Vector([value_67, value_70], 2))
                        local_t2p_l21334_105f6136f6_71 = _roots.bind(_Cell(value_71))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = _roots.keep(local_t2p_l21334_105f6136f6_71)
                    value_74 = value_73
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_64, value_75)
                _stmt_stack[-1].append(value_76)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l21332_4d2c8c9121_14
                if value_77.tag != 7:
                    raise PortableFault(1, None)
                value_78 = value_77._read(0)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_80)
                value_81 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("URL")
                _stmt_stack[-1].append(value_83)
                value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(False)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(False)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(True)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_79, value_82, value_85, value_86, value_87, value_88)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l21330_091672041f_1
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                def value_92(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365(state, capture0, _Cell(argument1))
                    def clone():
                        value_93 = capture0.get()
                        value_94 = _Cell(value_93)
                        return value_92(value_94)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365), (state, capture0,))
                value_95 = _roots.keep(value_92(value_91))
                local_t2p_l21335_8439801815_95 = value_95
                _roots.scopes[-1].append(local_t2p_l21335_8439801815_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_97 = [_Cell(item) for item in ("href", "origin", "protocol", "username", "password", "host", "hostname", "port", "pathname", "search", "hash",)]
                        value_98 = _Vector(value_97, 11)
                        local_t2p_l21336_ebda82c870_98 = _roots.bind(_Cell(value_98))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = _roots.keep(local_t2p_l21336_ebda82c870_98)
                    value_101 = value_100
                local_t2p_l21337_fbadab6278_101 = value_101
                _roots.scopes[-1].append(local_t2p_l21337_fbadab6278_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l21338_385775f6bb_102 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_104 = local_t2p_l21338_385775f6bb_102
                            value_105 = local_t2p_l21337_fbadab6278_101
                            if value_105 is None:
                                raise PortableFault(1, None)
                            value_106 = value_105.get()
                            value_107 = len(value_106.cells)
                            value_108 = int(value_107) & ((1 << 64) - 1)
                            value_109 = float(value_108)
                            value_110 = value_104 < value_109
                            value_111 = value_110
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_111:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_112 = local_t2p_l21337_fbadab6278_101
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112.get()
                                    value_114 = local_t2p_l21338_385775f6bb_102
                                    value_115 = value_114
                                    if math.isnan(value_115):
                                        value_115 = 0
                                    elif math.isinf(value_115):
                                        value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                                    else:
                                        value_115 = int(value_115)
                                    value_116 = int(value_115) & ((1 << 64) - 1)
                                    if value_116 < 0 or value_116 >= len(value_113.cells):
                                        raise PortableFault(1, None)
                                    value_117 = value_113.cells[value_116].get()
                                    local_t2p_l21339_d1043df4da_117 = value_117
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l21339_d1043df4da_117
                                    value_120 = "get " + value_119
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = local_t2p_l21335_8439801815_95
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l21339_d1043df4da_117
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    def value_127(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_128 = capture0.get()
                                            value_129 = value_128.clone() if value_128 is not None else None
                                            value_130 = _Cell(value_129)
                                            value_131 = capture1.get()
                                            value_132 = _Cell(value_131)
                                            return value_127(value_130, value_132)
                                        return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e), (state, capture0, capture1,))
                                    value_133 = _roots.keep(value_127(value_124, value_126))
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_121, value_122, value_134)
                                    _stmt_stack[-1].append(value_135)
                                    local_t2p_l21340_bfb48b9827_135 = value_135
                                    _roots.scopes[-1].append(local_t2p_l21340_bfb48b9827_135)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_137 = local_t2p_l21339_d1043df4da_117
                                    value_138 = value_137 == "origin"
                                    if value_138:
                                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                        _stmt_stack[-1].append(value_140)
                                        value_139 = value_140
                                    else:
                                        value_141 = local_t2p_l21339_d1043df4da_117
                                        value_142 = "set " + value_141
                                        value_143 = _Cell(value_142)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = local_t2p_l21335_8439801815_95
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = local_t2p_l21339_d1043df4da_117
                                        value_148 = _Cell(value_147)
                                        _stmt_stack[-1].append(value_148)
                                        def value_149(capture0, capture1):
                                            def invoke(argument2, argument3):
                                                return fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                value_150 = capture0.get()
                                                value_151 = value_150.clone() if value_150 is not None else None
                                                value_152 = _Cell(value_151)
                                                value_153 = capture1.get()
                                                value_154 = _Cell(value_153)
                                                return value_149(value_152, value_154)
                                            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14), (state, capture0, capture1,))
                                        value_155 = _roots.keep(value_149(value_146, value_148))
                                        value_156 = _Cell(value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_143, value_144, value_156)
                                        _stmt_stack[-1].append(value_157)
                                        value_139 = value_157
                                    local_t2p_l21341_dd1e7387ec_157 = value_139
                                    _roots.scopes[-1].append(local_t2p_l21341_dd1e7387ec_157)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l21332_4d2c8c9121_14
                                    if value_159.tag != 7:
                                        raise PortableFault(1, None)
                                    value_160 = value_159._read(0)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = local_t2p_l21339_d1043df4da_117
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = local_t2p_l21340_bfb48b9827_135
                                    value_165 = _storage._copy_722c8d56560652(value_164, False)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = local_t2p_l21341_dd1e7387ec_157
                                    value_168 = _storage._copy_722c8d56560652(value_167, False)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(True)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_161, value_163, value_166, value_169, value_170)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_172 = local_t2p_l21338_385775f6bb_102
                                value_173 = value_172 + 1.0
                                local_t2p_l21338_385775f6bb_102 = value_173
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
                value_174 = local_t2p_l21335_8439801815_95
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                def value_176(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_177 = capture0.get()
                        value_178 = value_177.clone() if value_177 is not None else None
                        value_179 = _Cell(value_178)
                        return value_176(value_179)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f), (state, capture0,))
                value_180 = _roots.keep(value_176(value_175))
                local_t2p_l21342_b3d2e441b1_180 = value_180
                _roots.scopes[-1].append(local_t2p_l21342_b3d2e441b1_180)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_182 = local_t2p_l21332_4d2c8c9121_14
                if value_182.tag != 7:
                    raise PortableFault(1, None)
                value_183 = value_182._read(0)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell("toString")
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("toString")
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(0.0)
                _stmt_stack[-1].append(value_187)
                value_188 = local_t2p_l21342_b3d2e441b1_180
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_186, value_187, value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(True)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(True)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(True)
                _stmt_stack[-1].append(value_194)
                value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_184, value_185, value_191, value_192, value_193, value_194)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_196 = local_t2p_l21332_4d2c8c9121_14
                if value_196.tag != 7:
                    raise PortableFault(1, None)
                value_197 = value_196._read(0)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell("toJSON")
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell("toJSON")
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(0.0)
                _stmt_stack[-1].append(value_201)
                value_202 = local_t2p_l21342_b3d2e441b1_180
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_200, value_201, value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(True)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(True)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(True)
                _stmt_stack[-1].append(value_208)
                value_209 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_198, value_199, value_205, value_206, value_207, value_208)
            except (_Return, _Thrown) as _stmt_error:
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
                value_210 = local_t2p_l21333_91a19a920c_29
                value_211 = _storage._copy_722c8d56560652(value_210, False)
                _roots.operands[0].append(value_211)
                return value_211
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

def fn_t2p_rt_browser_program_ts_transports_175_7518afdddd(state, local_t2p_l21343_52e4e5a664_0):
    "Generated function: fn_t2p_rt_browser_program_ts_transports_175_7518afdddd"
    with state._heap.frame(state, (local_t2p_l21343_52e4e5a664_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l21344_03d12abae1_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l21344_03d12abae1_2)
                    value_5 = value_4
                local_t2p_l21345_a6c88b4a4e_5 = value_5
                _roots.scopes[-1].append(local_t2p_l21345_a6c88b4a4e_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_browser_program_ts_channels_17458_00bc3fc568.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l21343_52e4e5a664_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21345_a6c88b4a4e_5
                if not isinstance(value_7, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                value_10 = _roots.keep(value_7.entries.get(id(value_8)))
                if value_10 is None:
                    value_11 = value_9
                else:
                    value_11 = value_10[1]
                value_12 = _roots.keep(value_11)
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697 = False
def fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697(state, local_t2p_l21346_1179eb561c_0, local_t2p_l21347_e53334254a_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697 = True
    with state._heap.frame(state, (local_t2p_l21346_1179eb561c_0, local_t2p_l21347_e53334254a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21346_1179eb561c_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[13].get() if value_4._addressed & (1 << 13) else value_4._fields[13])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l21346_1179eb561c_0.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = fn_t2p_rt_browser_program_ts_transports_175_7518afdddd(state, value_10)
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = len(value_12.cells)
                    value_14 = int(value_13) & ((1 << 64) - 1)
                    value_15 = float(value_14)
                    value_16 = value_15 != 0.0
                    value_8 = value_16
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: document transport already attached or retired")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_17)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l21347_e53334254a_1.get()
                                value_20 = Type_t2p_rt_browser_program_ts_DocumentTransp_f0e5a8191f(value_19)
                                local_t2p_l21348_990b3c52f9_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l21348_990b3c52f9_20)
                            value_23 = value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_24], 1))
                        local_t2p_l21349_fb9411d21a_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l21349_fb9411d21a_25)
                    value_28 = value_27
                local_t2p_l21350_6b9c281148_28 = value_28
                _roots.scopes[-1].append(local_t2p_l21350_6b9c281148_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = state.global_t2p_rt_browser_program_ts_channels_17458_00bc3fc568.get()
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l21346_1179eb561c_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l21350_6b9c281148_28
                if not isinstance(value_30, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_30.check(state._heap, value_31, 1, "t2p: invalid weak-table handle")
                value_30.set_entry(value_31, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310 = False
def fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310(state, local_t2p_l21351_0dfc042eac_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310"
    global _linked_fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310, unit_232313f05355, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310 = True
    with state._heap.frame(state, (local_t2p_l21351_0dfc042eac_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l21352_9b0bc151f2_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l21352_9b0bc151f2_2)
                    value_5 = value_4
                local_t2p_l21353_360a759ba5_5 = value_5
                _roots.scopes[-1].append(local_t2p_l21353_360a759ba5_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l21351_0dfc042eac_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_program_ts_transports_175_7518afdddd(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l21354_99b4cf9bd3_9 = value_9
                _roots.scopes[-1].append(local_t2p_l21354_99b4cf9bd3_9)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l21355_a546e5af40_10 = _roots.bind(_Cell(0.0))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = state.global_t2p_rt_browser_program_ts_documentSocket_9f3c7f87b2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l21351_0dfc042eac_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l21353_360a759ba5_5
                if not isinstance(value_12, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_12.check(state._heap, value_13, 1, "t2p: invalid weak-table handle")
                value_12.set_entry(value_13, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l21356_ec083e77d2_15 = value_15
                _roots.scopes[-1].append(local_t2p_l21356_ec083e77d2_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l21356_ec083e77d2_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4(state, capture0, _Cell(argument1))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4), (state, capture0,))
                value_22 = _roots.keep(value_19(value_18))
                local_t2p_l21357_53eff75312_22 = value_22
                _roots.scopes[-1].append(local_t2p_l21357_53eff75312_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l21351_0dfc042eac_0.get()
                _stmt_stack[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("EventTarget")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_27, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("WebSocket.prototype")
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    try:
                        value_33 = [_Cell(item) for item in ("protocol", "extensions", "binaryType", "bufferedAmount", "onopen", "onerror", "onclose", "onmessage",)]
                        value_34 = _Vector(value_33, 8)
                        local_t2p_l21358_74061dec13_34 = _roots.bind(_Cell(value_34))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l21358_74061dec13_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_31, value_32, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l21359_d8999e3ad0_39 = value_39
                _roots.scopes[-1].append(local_t2p_l21359_d8999e3ad0_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = _Cell("WebSocket")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(1.0)
                _stmt_stack[-1].append(value_42)
                def value_43():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_43()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05), (state, ))
                value_44 = _roots.keep(value_43())
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l21351_0dfc042eac_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l21353_360a759ba5_5
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _roots.keep(local_t2p_l21355_a546e5af40_10)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l21356_ec083e77d2_15
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                def value_54(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_55 = capture0.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture1.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture2.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture3.get()
                        value_62 = _Cell(value_61)
                        return value_54(value_56, value_58, value_60, value_62)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9), (state, capture0, capture1, capture2, capture3,))
                value_63 = _roots.keep(value_54(value_47, value_49, value_51, value_53))
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("function WebSocket() { [native code] }")
                _stmt_stack[-1].append(value_65)
                value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_41, value_42, value_45, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l21360_e717d15f0b_66 = _roots.bind(_Cell(value_66))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l21360_e717d15f0b_66.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _storage._read_tag_722c8d56560652(value_68, _roots.operands[-1])
                value_70 = value_69 != 7
                value_71 = value_70
                if not value_70:
                    value_72 = local_t2p_l21359_d8999e3ad0_39
                    value_73 = _storage._read_tag_722c8d56560652(value_72, _roots.operands[-1])
                    value_74 = value_73 != 7
                    value_71 = value_74
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_75 = _Cell("t2p: missing WebSocket prototype")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_75)
                        _stmt_stack[-1].append(value_76)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l21360_e717d15f0b_66.get()
                _stmt_stack[-1].append(value_77)
                if value_77.tag != 7:
                    raise PortableFault(1, None)
                value_78 = value_77._read(0)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("prototype")
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l21359_d8999e3ad0_39
                value_82 = _storage._copy_722c8d56560652(value_81, False)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(False)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(False)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_79, value_80, value_83, value_84, value_85, value_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l21359_d8999e3ad0_39
                if value_88.tag != 7:
                    raise PortableFault(1, None)
                value_89 = value_88._read(0)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("constructor")
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l21360_e717d15f0b_66.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _storage._copy_722c8d56560652(value_92, False)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(False)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(True)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(True)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_90, value_91, value_94, value_95, value_96, value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_99 = [_Cell(item) for item in ("CONNECTING", "OPEN", "CLOSING", "CLOSED",)]
                        value_100 = _Vector(value_99, 4)
                        local_t2p_l21361_82462f88b5_100 = _roots.bind(_Cell(value_100))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l21361_82462f88b5_100)
                    value_103 = value_102
                local_t2p_l21362_b0d2f1b28c_103 = value_103
                _roots.scopes[-1].append(local_t2p_l21362_b0d2f1b28c_103)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l21363_49fa71cf8f_104 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_106 = local_t2p_l21363_49fa71cf8f_104
                            value_107 = local_t2p_l21362_b0d2f1b28c_103
                            if value_107 is None:
                                raise PortableFault(1, None)
                            value_108 = value_107.get()
                            value_109 = len(value_108.cells)
                            value_110 = int(value_109) & ((1 << 64) - 1)
                            value_111 = float(value_110)
                            value_112 = value_106 < value_111
                            value_113 = value_112
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_113:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l21360_e717d15f0b_66.get()
                                _stmt_stack[-1].append(value_114)
                                if value_114.tag != 7:
                                    raise PortableFault(1, None)
                                value_115 = value_114._read(0)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l21362_b0d2f1b28c_103
                                if value_117 is None:
                                    raise PortableFault(1, None)
                                value_118 = value_117.get()
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l21363_49fa71cf8f_104
                                value_120 = value_119
                                if math.isnan(value_120):
                                    value_120 = 0
                                elif math.isinf(value_120):
                                    value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                                else:
                                    value_120 = int(value_120)
                                value_121 = int(value_120) & ((1 << 64) - 1)
                                if value_121 < 0 or value_121 >= len(value_118.cells):
                                    raise PortableFault(1, None)
                                value_122 = value_118.cells[value_121].get()
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = local_t2p_l21363_49fa71cf8f_104
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell(True)
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell(False)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(False)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_116, value_123, value_127, value_128, value_129, value_130)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_132 = local_t2p_l21359_d8999e3ad0_39
                                if value_132.tag != 7:
                                    raise PortableFault(1, None)
                                value_133 = value_132._read(0)
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l21362_b0d2f1b28c_103
                                if value_135 is None:
                                    raise PortableFault(1, None)
                                value_136 = value_135.get()
                                _stmt_stack[-1].append(value_136)
                                value_137 = local_t2p_l21363_49fa71cf8f_104
                                value_138 = value_137
                                if math.isnan(value_138):
                                    value_138 = 0
                                elif math.isinf(value_138):
                                    value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                                else:
                                    value_138 = int(value_138)
                                value_139 = int(value_138) & ((1 << 64) - 1)
                                if value_139 < 0 or value_139 >= len(value_136.cells):
                                    raise PortableFault(1, None)
                                value_140 = value_136.cells[value_139].get()
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = local_t2p_l21363_49fa71cf8f_104
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell(True)
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(False)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(False)
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_134, value_141, value_145, value_146, value_147, value_148)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_150 = local_t2p_l21363_49fa71cf8f_104
                                value_151 = value_150 + 1.0
                                local_t2p_l21363_49fa71cf8f_104 = value_151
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
                value_152 = local_t2p_l21359_d8999e3ad0_39
                if value_152.tag != 7:
                    raise PortableFault(1, None)
                value_153 = value_152._read(0)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell("readyState")
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell("get readyState")
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(0.0)
                _stmt_stack[-1].append(value_157)
                value_158 = local_t2p_l21357_53eff75312_22
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                def value_160(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_161 = capture0.get()
                        value_162 = value_161.clone() if value_161 is not None else None
                        value_163 = _Cell(value_162)
                        return value_160(value_163)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e), (state, capture0,))
                value_164 = _roots.keep(value_160(value_159))
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_156, value_157, value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(True)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_154, value_155, value_167, value_169, value_170)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_172 = local_t2p_l21359_d8999e3ad0_39
                if value_172.tag != 7:
                    raise PortableFault(1, None)
                value_173 = value_172._read(0)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("send")
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell("send")
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(1.0)
                _stmt_stack[-1].append(value_177)
                value_178 = local_t2p_l21351_0dfc042eac_0.get()
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = local_t2p_l21354_99b4cf9bd3_9
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = local_t2p_l21357_53eff75312_22
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                def value_184(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_185 = capture0.get()
                        value_186 = _Cell(value_185)
                        value_187 = capture1.get()
                        value_188 = _Cell(value_187)
                        value_189 = capture2.get()
                        value_190 = value_189.clone() if value_189 is not None else None
                        value_191 = _Cell(value_190)
                        return value_184(value_186, value_188, value_191)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2), (state, capture0, capture1, capture2,))
                value_192 = _roots.keep(value_184(value_179, value_181, value_183))
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_176, value_177, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(True)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(True)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(True)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_174, value_175, value_195, value_196, value_197, value_198)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_200 = local_t2p_l21359_d8999e3ad0_39
                if value_200.tag != 7:
                    raise PortableFault(1, None)
                value_201 = value_200._read(0)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell("close")
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell("close")
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(0.0)
                _stmt_stack[-1].append(value_205)
                value_206 = local_t2p_l21357_53eff75312_22
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                def value_208(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_209 = capture0.get()
                        value_210 = value_209.clone() if value_209 is not None else None
                        value_211 = _Cell(value_210)
                        return value_208(value_211)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e), (state, capture0,))
                value_212 = _roots.keep(value_208(value_207))
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_204, value_205, value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(True)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(True)
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(True)
                _stmt_stack[-1].append(value_218)
                value_219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_202, value_203, value_215, value_216, value_217, value_218)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l21364_5791df30df_219 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l21365_b2ab7cd56f_220 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_222 = local_t2p_l21351_0dfc042eac_0.get()
                if value_222 is None:
                    raise PortableFault(1, None)
                value_223 = value_222.get()
                value_224 = (value_223._fields[0].get() if value_223._addressed & (1 << 0) else value_223._fields[0])
                if value_224 is None:
                    raise PortableFault(1, None)
                value_225 = value_224.get()
                value_226 = (value_225._fields[0].get() if value_225._addressed & (1 << 0) else value_225._fields[0])
                value_227 = _storage._copy_722c8d56560652(value_226, False)
                local_t2p_l21366_db273aefda_227 = value_227
                _roots.scopes[-1].append(local_t2p_l21366_db273aefda_227)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_229 = local_t2p_l21366_db273aefda_227
                value_230 = _storage._read_tag_722c8d56560652(value_229, _roots.operands[-1])
                value_231 = value_230 == 7
                if value_231:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l21367_24e7e4b923_231 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_233 = local_t2p_l21367_24e7e4b923_231
                                    value_234 = local_t2p_l21366_db273aefda_227
                                    if value_234.tag != 7:
                                        raise PortableFault(1, None)
                                    value_235 = value_234._read(0)
                                    if value_235 is None:
                                        raise PortableFault(1, None)
                                    value_236 = value_235.get()
                                    value_237 = (value_236._fields[3].get() if value_236._addressed & (1 << 3) else value_236._fields[3])
                                    if value_237 is None:
                                        raise PortableFault(1, None)
                                    value_238 = value_237.get()
                                    value_239 = len(value_238.cells)
                                    value_240 = int(value_239) & ((1 << 64) - 1)
                                    value_241 = float(value_240)
                                    value_242 = value_233 < value_241
                                    value_243 = value_242
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_243:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_244 = local_t2p_l21366_db273aefda_227
                                            if value_244.tag != 7:
                                                raise PortableFault(1, None)
                                            value_245 = value_244._read(0)
                                            if value_245 is None:
                                                raise PortableFault(1, None)
                                            value_246 = value_245.get()
                                            value_247 = (value_246._fields[3].get() if value_246._addressed & (1 << 3) else value_246._fields[3])
                                            if value_247 is None:
                                                raise PortableFault(1, None)
                                            value_248 = value_247.get()
                                            value_249 = local_t2p_l21367_24e7e4b923_231
                                            value_250 = value_249
                                            if math.isnan(value_250):
                                                value_250 = 0
                                            elif math.isinf(value_250):
                                                value_250 = ((1 << 64) - 1) if value_250 > 0 else 0
                                            else:
                                                value_250 = int(value_250)
                                            value_251 = int(value_250) & ((1 << 64) - 1)
                                            if value_251 < 0 or value_251 >= len(value_248.cells):
                                                raise PortableFault(1, None)
                                            value_252 = value_248.cells[value_251].get()
                                            local_t2p_l21368_ee13c2fc3e_252 = _roots.bind(_Cell(value_252))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_254 = local_t2p_l21368_ee13c2fc3e_252.get()
                                            _stmt_stack[-1].append(value_254)
                                            if value_254 is None:
                                                raise PortableFault(1, None)
                                            value_255 = value_254.get()
                                            _stmt_stack[-1].append(value_255)
                                            value_256 = (value_255._fields[0].get() if value_255._addressed & (1 << 0) else value_255._fields[0])
                                            _stmt_stack[-1].append(value_256)
                                            value_257 = _storage._read_tag_722c8d56560652(value_256, _roots.operands[-1])
                                            value_258 = value_257 == 4
                                            value_259 = value_258
                                            if value_258:
                                                value_260 = local_t2p_l21368_ee13c2fc3e_252.get()
                                                _stmt_stack[-1].append(value_260)
                                                if value_260 is None:
                                                    raise PortableFault(1, None)
                                                value_261 = value_260.get()
                                                _stmt_stack[-1].append(value_261)
                                                value_262 = (value_261._fields[0].get() if value_261._addressed & (1 << 0) else value_261._fields[0])
                                                _stmt_stack[-1].append(value_262)
                                                if value_262.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_263 = value_262._read(0)
                                                value_264 = value_263 == "fetch"
                                                value_259 = value_264
                                            value_265 = value_259
                                            if value_259:
                                                value_266 = local_t2p_l21368_ee13c2fc3e_252.get()
                                                _stmt_stack[-1].append(value_266)
                                                if value_266 is None:
                                                    raise PortableFault(1, None)
                                                value_267 = value_266.get()
                                                _stmt_stack[-1].append(value_267)
                                                value_268 = (value_267._fields[4].get() if value_267._addressed & (1 << 4) else value_267._fields[4])
                                                value_269 = not (value_268)
                                                value_265 = value_269
                                            value_270 = value_265
                                            if value_265:
                                                value_271 = local_t2p_l21368_ee13c2fc3e_252.get()
                                                _stmt_stack[-1].append(value_271)
                                                if value_271 is None:
                                                    raise PortableFault(1, None)
                                                value_272 = value_271.get()
                                                _stmt_stack[-1].append(value_272)
                                                value_273 = (value_272._fields[8].get() if value_272._addressed & (1 << 8) else value_272._fields[8])
                                                value_274 = value_273 != ""
                                                value_270 = value_274
                                            if value_270:
                                                def value_275():
                                                    nonlocal local_t2p_l21364_5791df30df_219, local_t2p_l21365_b2ab7cd56f_220, local_t2p_l21367_24e7e4b923_231
                                                    with _roots.heap.statement_context:
                                                        value_276 = None
                                                        try:
                                                            value_278 = local_t2p_l21368_ee13c2fc3e_252.get()
                                                            _stmt_stack[-1].append(value_278)
                                                            if value_278 is None:
                                                                raise PortableFault(1, None)
                                                            value_279 = value_278.get()
                                                            _stmt_stack[-1].append(value_279)
                                                            value_277 = value_279
                                                        except PortableFault as value_280:
                                                            value_276 = value_280
                                                            value_277 = None
                                                        value_281 = _Cell("fetch")
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = _Cell("function fetch() { [native code] }")
                                                        _stmt_stack[-1].append(value_283)
                                                        value_284 = _Cell(False)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = _Cell(True)
                                                        _stmt_stack[-1].append(value_285)
                                                        value_286 = local_t2p_l21351_0dfc042eac_0.get()
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = _Cell(value_286)
                                                        _stmt_stack[-1].append(value_287)
                                                        def value_288(capture0):
                                                            def invoke(argument1, argument2, argument3, argument4):
                                                                return fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                            def clone():
                                                                value_289 = capture0.get()
                                                                value_290 = _Cell(value_289)
                                                                return value_288(value_290)
                                                            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c), (state, capture0,))
                                                        value_291 = _roots.keep(value_288(value_287))
                                                        value_292 = _Cell(value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_281, value_282, value_283, value_284, value_285, value_292)
                                                        _stmt_stack[-1].append(value_293)
                                                        if value_276 is not None:
                                                            raise value_276
                                                        value_277._cell(1).value = _storage._store_722c8d56560652(value_277._cell(1).value, value_293)
                                                    try:
                                                        value_294 = None
                                                        try:
                                                            value_296 = local_t2p_l21368_ee13c2fc3e_252.get()
                                                            if value_296 is None:
                                                                raise PortableFault(1, None)
                                                            value_297 = value_296.get()
                                                            value_295 = value_297
                                                        except PortableFault as value_298:
                                                            value_294 = value_298
                                                            value_295 = None
                                                        if value_294 is not None:
                                                            raise value_294
                                                        value_295._cell(8).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l21365_b2ab7cd56f_220 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_275()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_299 = local_t2p_l21368_ee13c2fc3e_252.get()
                                            _stmt_stack[-1].append(value_299)
                                            if value_299 is None:
                                                raise PortableFault(1, None)
                                            value_300 = value_299.get()
                                            _stmt_stack[-1].append(value_300)
                                            value_301 = (value_300._fields[0].get() if value_300._addressed & (1 << 0) else value_300._fields[0])
                                            _stmt_stack[-1].append(value_301)
                                            value_302 = _storage._read_tag_722c8d56560652(value_301, _roots.operands[-1])
                                            value_303 = value_302 == 4
                                            value_304 = value_303
                                            if value_303:
                                                value_305 = local_t2p_l21368_ee13c2fc3e_252.get()
                                                _stmt_stack[-1].append(value_305)
                                                if value_305 is None:
                                                    raise PortableFault(1, None)
                                                value_306 = value_305.get()
                                                _stmt_stack[-1].append(value_306)
                                                value_307 = (value_306._fields[0].get() if value_306._addressed & (1 << 0) else value_306._fields[0])
                                                _stmt_stack[-1].append(value_307)
                                                if value_307.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_308 = value_307._read(0)
                                                value_309 = value_308 == "WebSocket"
                                                value_304 = value_309
                                            value_310 = value_304
                                            if value_304:
                                                value_311 = local_t2p_l21368_ee13c2fc3e_252.get()
                                                _stmt_stack[-1].append(value_311)
                                                if value_311 is None:
                                                    raise PortableFault(1, None)
                                                value_312 = value_311.get()
                                                _stmt_stack[-1].append(value_312)
                                                value_313 = (value_312._fields[4].get() if value_312._addressed & (1 << 4) else value_312._fields[4])
                                                value_314 = not (value_313)
                                                value_310 = value_314
                                            value_315 = value_310
                                            if value_310:
                                                value_316 = local_t2p_l21368_ee13c2fc3e_252.get()
                                                _stmt_stack[-1].append(value_316)
                                                if value_316 is None:
                                                    raise PortableFault(1, None)
                                                value_317 = value_316.get()
                                                _stmt_stack[-1].append(value_317)
                                                value_318 = (value_317._fields[8].get() if value_317._addressed & (1 << 8) else value_317._fields[8])
                                                value_319 = value_318 != ""
                                                value_315 = value_319
                                            if value_315:
                                                def value_320():
                                                    nonlocal local_t2p_l21364_5791df30df_219, local_t2p_l21365_b2ab7cd56f_220, local_t2p_l21367_24e7e4b923_231
                                                    try:
                                                        value_321 = None
                                                        try:
                                                            value_323 = local_t2p_l21368_ee13c2fc3e_252.get()
                                                            if value_323 is None:
                                                                raise PortableFault(1, None)
                                                            value_324 = value_323.get()
                                                            value_322 = value_324
                                                        except PortableFault as value_325:
                                                            value_321 = value_325
                                                            value_322 = None
                                                        value_326 = local_t2p_l21360_e717d15f0b_66.get()
                                                        value_327 = _storage._copy_722c8d56560652(value_326, False)
                                                        if value_321 is not None:
                                                            raise value_321
                                                        value_322._cell(1).value = _storage._store_722c8d56560652(value_322._cell(1).value, value_327)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_328 = None
                                                        try:
                                                            value_330 = local_t2p_l21368_ee13c2fc3e_252.get()
                                                            if value_330 is None:
                                                                raise PortableFault(1, None)
                                                            value_331 = value_330.get()
                                                            value_329 = value_331
                                                        except PortableFault as value_332:
                                                            value_328 = value_332
                                                            value_329 = None
                                                        if value_328 is not None:
                                                            raise value_328
                                                        value_329._cell(8).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l21364_5791df30df_219 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_320()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_333 = local_t2p_l21367_24e7e4b923_231
                                        value_334 = value_333 + 1.0
                                        local_t2p_l21367_24e7e4b923_231 = value_334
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
                value_335 = local_t2p_l21365_b2ab7cd56f_220
                value_336 = not (value_335)
                value_337 = value_336
                if not value_336:
                    value_338 = local_t2p_l21364_5791df30df_219
                    value_339 = not (value_338)
                    value_337 = value_339
                if value_337:
                    _stmt_stack.append([])
                    try:
                        value_340 = _Cell("t2p: expected unbound browser transport descriptors")
                        _stmt_stack[-1].append(value_340)
                        value_341 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_340)
                        _stmt_stack[-1].append(value_341)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7 = False
def fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7(state, local_t2p_l21369_ddc87840fa_0) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7"
    global _linked_fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7 = True
    with state._heap.frame(state, (local_t2p_l21369_ddc87840fa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l21370_12e9c3d760_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l21370_12e9c3d760_2)
                    value_5 = value_4
                local_t2p_l21371_5322a9bca1_5 = value_5
                _roots.scopes[-1].append(local_t2p_l21371_5322a9bca1_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_browser_program_ts_documentSocket_9f3c7f87b2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l21369_ddc87840fa_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21371_5322a9bca1_5
                if not isinstance(value_7, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                value_10 = _roots.keep(value_7.entries.get(id(value_8)))
                if value_10 is None:
                    value_11 = value_9
                else:
                    value_11 = value_10[1]
                value_12 = _roots.keep(value_11)
                local_t2p_l21372_407e80d58a_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l21372_407e80d58a_12.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_18 == 0.0
                value_20 = value_19
                if not value_19:
                    value_21 = local_t2p_l21369_ddc87840fa_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[13].get() if value_22._addressed & (1 << 13) else value_22._fields[13])
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = (value_24._fields[7].get() if value_24._addressed & (1 << 7) else value_24._fields[7])
                    value_20 = value_25
                if value_20:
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
                value_26 = local_t2p_l21369_ddc87840fa_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_t2p_rt_browser_program_ts_transports_175_7518afdddd(state, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l21373_6cea36b939_28 = _roots.bind(_Cell(value_28))
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l21372_407e80d58a_12.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = len(value_31.cells)
                value_33 = int(value_32) & ((1 << 64) - 1)
                value_34 = float(value_33)
                local_t2p_l21374_e0b8597911_34 = value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l21375_3ff8842c99_35 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_37 = local_t2p_l21375_3ff8842c99_35
                            value_38 = local_t2p_l21374_e0b8597911_34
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
                                    value_41 = local_t2p_l21372_407e80d58a_12.get()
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
                                    local_t2p_l21376_3c56d79d41_45 = _roots.bind(_Cell(value_45))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l21377_f93bea4606_46 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_48 = local_t2p_l21377_f93bea4606_46
                                                value_49 = local_t2p_l21372_407e80d58a_12.get()
                                                if value_49 is None:
                                                    raise PortableFault(1, None)
                                                value_50 = value_49.get()
                                                value_51 = len(value_50.cells)
                                                value_52 = int(value_51) & ((1 << 64) - 1)
                                                value_53 = float(value_52)
                                                value_54 = value_48 < value_53
                                                value_55 = value_54
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_55:
                                                break
                                            try:
                                                def value_56():
                                                    nonlocal local_t2p_l21374_e0b8597911_34, local_t2p_l21375_3ff8842c99_35, local_t2p_l21377_f93bea4606_46
                                                    try:
                                                        value_57 = None
                                                        try:
                                                            value_59 = local_t2p_l21372_407e80d58a_12.get()
                                                            if value_59 is None:
                                                                raise PortableFault(1, None)
                                                            value_60 = value_59.get()
                                                            value_58 = value_60
                                                        except PortableFault as value_61:
                                                            value_57 = value_61
                                                            value_58 = None
                                                        value_62 = local_t2p_l21377_f93bea4606_46
                                                        value_63 = value_62 - 1.0
                                                        value_64 = value_63
                                                        if math.isnan(value_64):
                                                            value_64 = 0
                                                        elif math.isinf(value_64):
                                                            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                                        else:
                                                            value_64 = int(value_64)
                                                        value_65 = int(value_64) & ((1 << 64) - 1)
                                                        value_66 = local_t2p_l21372_407e80d58a_12.get()
                                                        if value_66 is None:
                                                            raise PortableFault(1, None)
                                                        value_67 = value_66.get()
                                                        value_68 = local_t2p_l21377_f93bea4606_46
                                                        value_69 = value_68
                                                        if math.isnan(value_69):
                                                            value_69 = 0
                                                        elif math.isinf(value_69):
                                                            value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                                        else:
                                                            value_69 = int(value_69)
                                                        value_70 = int(value_69) & ((1 << 64) - 1)
                                                        if value_70 < 0 or value_70 >= len(value_67.cells):
                                                            raise PortableFault(1, None)
                                                        value_71 = value_67.cells[value_70].get()
                                                        if value_57 is not None:
                                                            raise value_57
                                                        if value_65 < 0 or value_65 >= len(value_58.cells):
                                                            raise PortableFault(1, None)
                                                        value_58.cells[value_65].value = value_71
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_56()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_72():
                                                    nonlocal local_t2p_l21374_e0b8597911_34, local_t2p_l21375_3ff8842c99_35, local_t2p_l21377_f93bea4606_46
                                                    try:
                                                        value_73 = local_t2p_l21377_f93bea4606_46
                                                        value_74 = value_73 + 1.0
                                                        local_t2p_l21377_f93bea4606_46 = value_74
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_72()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l21372_407e80d58a_12.get()
                                    _stmt_stack[-1].append(value_75)
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = len(value_76.cells)
                                    value_78 = int(value_77) & ((1 << 64) - 1)
                                    value_79 = value_78 > 0
                                    if value_79:
                                        def value_80():
                                            nonlocal local_t2p_l21374_e0b8597911_34, local_t2p_l21375_3ff8842c99_35
                                            _stmt_stack.append([])
                                            try:
                                                value_81 = local_t2p_l21372_407e80d58a_12.get()
                                                _stmt_stack[-1].append(value_81)
                                                value_82 = local_t2p_l21372_407e80d58a_12.get()
                                                _stmt_stack[-1].append(value_82)
                                                if value_82 is None:
                                                    raise PortableFault(1, None)
                                                value_83 = value_82.get()
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = len(value_83.cells)
                                                value_85 = int(value_84) & ((1 << 64) - 1)
                                                value_86 = value_85 - 1
                                                value_87 = int(value_86) & ((1 << 64) - 1)
                                                if value_81 is None:
                                                    raise PortableFault(1, None)
                                                value_88 = value_81.get()
                                                _stmt_stack[-1].append(value_88)
                                                if value_87 < 0 or value_87 > len(value_88.cells):
                                                    raise PortableFault(1, None)
                                                for value_89 in value_88.cells[value_87:]:
                                                    value_89.clear()
                                                del value_88.cells[value_87:]
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_80()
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
                                    local_t2p_l21378_e2a7f71dfa_89 = _roots.bind(_Cell("error"))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l21379_af96b97f2b_90 = _roots.bind(_Cell(""))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_92 = local_t2p_l21373_6cea36b939_28.get()
                                    _stmt_stack[-1].append(value_92)
                                    if value_92 is None:
                                        raise PortableFault(1, None)
                                    value_93 = value_92.get()
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = len(value_93.cells)
                                    value_95 = int(value_94) & ((1 << 64) - 1)
                                    value_96 = float(value_95)
                                    value_97 = value_96 != 0.0
                                    if value_97:
                                        def value_98():
                                            nonlocal local_t2p_l21374_e0b8597911_34, local_t2p_l21375_3ff8842c99_35
                                            with _roots.heap.statement_context:
                                                value_99 = local_t2p_l21376_3c56d79d41_45.get()
                                                _stmt_stack[-1].append(value_99)
                                                if value_99 is None:
                                                    raise PortableFault(1, None)
                                                value_100 = value_99.get()
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = (value_100._fields[1].get() if value_100._addressed & (1 << 1) else value_100._fields[1])
                                                value_102 = value_101 == 0.0
                                                if value_102:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_103 = local_t2p_l21373_6cea36b939_28.get()
                                                            _stmt_stack[-1].append(value_103)
                                                            if value_103 is None:
                                                                raise PortableFault(1, None)
                                                            value_104 = value_103.get()
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = 0.0
                                                            if math.isnan(value_105):
                                                                value_105 = 0
                                                            elif math.isinf(value_105):
                                                                value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                                                            else:
                                                                value_105 = int(value_105)
                                                            value_106 = int(value_105) & ((1 << 64) - 1)
                                                            if value_106 < 0 or value_106 >= len(value_104.cells):
                                                                raise PortableFault(1, None)
                                                            value_107 = value_104.cells[value_106].get()
                                                            _stmt_stack[-1].append(value_107)
                                                            if value_107 is None:
                                                                raise PortableFault(1, None)
                                                            value_108 = value_107.get()
                                                            _stmt_stack[-1].append(value_108)
                                                            value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                                                            _stmt_stack[-1].append(value_109)
                                                            value_110 = local_t2p_l21376_3c56d79d41_45.get()
                                                            _stmt_stack[-1].append(value_110)
                                                            if value_110 is None:
                                                                raise PortableFault(1, None)
                                                            value_111 = value_110.get()
                                                            _stmt_stack[-1].append(value_111)
                                                            value_112 = (value_111._fields[2].get() if value_111._addressed & (1 << 2) else value_111._fields[2])
                                                            value_113 = local_t2p_l21376_3c56d79d41_45.get()
                                                            _stmt_stack[-1].append(value_113)
                                                            if value_113 is None:
                                                                raise PortableFault(1, None)
                                                            value_114 = value_113.get()
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = (value_114._fields[3].get() if value_114._addressed & (1 << 3) else value_114._fields[3])
                                                            if value_109 is None:
                                                                raise PortableFault(1, None)
                                                            value_116 = value_109.invoke(2.0, value_112, value_115, "")
                                                            _stmt_stack[-1].append(value_116)
                                                            local_t2p_l21380_3c82b7a1e5_116 = value_116
                                                            _roots.scopes[-1].append(local_t2p_l21380_3c82b7a1e5_116)
                                                        with _roots.heap.statement_context:
                                                            value_118 = local_t2p_l21380_3c82b7a1e5_116
                                                            if value_118 is None:
                                                                raise PortableFault(1, None)
                                                            value_119 = value_118.get()
                                                            _stmt_stack[-1].append(value_119)
                                                            value_120 = (value_119._fields[0].get() if value_119._addressed & (1 << 0) else value_119._fields[0])
                                                            value_121 = value_120 == 1.0
                                                            if value_121:
                                                                try:
                                                                    value_122 = None
                                                                    try:
                                                                        value_124 = local_t2p_l21376_3c56d79d41_45.get()
                                                                        if value_124 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_125 = value_124.get()
                                                                        value_123 = value_125
                                                                    except PortableFault as value_126:
                                                                        value_122 = value_126
                                                                        value_123 = None
                                                                    if value_122 is not None:
                                                                        raise value_122
                                                                    value_123._cell(5).value = True
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    value_127 = None
                                                                    try:
                                                                        value_129 = local_t2p_l21376_3c56d79d41_45.get()
                                                                        if value_129 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_130 = value_129.get()
                                                                        value_128 = value_130
                                                                    except PortableFault as value_131:
                                                                        value_127 = value_131
                                                                        value_128 = None
                                                                    if value_127 is not None:
                                                                        raise value_127
                                                                    value_128._cell(1).value = 1.0
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    local_t2p_l21378_e2a7f71dfa_89.value = "open"
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_132 = local_t2p_l21376_3c56d79d41_45.get()
                                                        _stmt_stack[-1].append(value_132)
                                                        if value_132 is None:
                                                            raise PortableFault(1, None)
                                                        value_133 = value_132.get()
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = (value_133._fields[1].get() if value_133._addressed & (1 << 1) else value_133._fields[1])
                                                        value_135 = value_134 == 1.0
                                                        if value_135:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_136 = local_t2p_l21373_6cea36b939_28.get()
                                                                    _stmt_stack[-1].append(value_136)
                                                                    if value_136 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_137 = value_136.get()
                                                                    _stmt_stack[-1].append(value_137)
                                                                    value_138 = 0.0
                                                                    if math.isnan(value_138):
                                                                        value_138 = 0
                                                                    elif math.isinf(value_138):
                                                                        value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                                                                    else:
                                                                        value_138 = int(value_138)
                                                                    value_139 = int(value_138) & ((1 << 64) - 1)
                                                                    if value_139 < 0 or value_139 >= len(value_137.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_140 = value_137.cells[value_139].get()
                                                                    _stmt_stack[-1].append(value_140)
                                                                    if value_140 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_141 = value_140.get()
                                                                    _stmt_stack[-1].append(value_141)
                                                                    value_142 = (value_141._fields[0].get() if value_141._addressed & (1 << 0) else value_141._fields[0])
                                                                    _stmt_stack[-1].append(value_142)
                                                                    value_143 = local_t2p_l21376_3c56d79d41_45.get()
                                                                    _stmt_stack[-1].append(value_143)
                                                                    if value_143 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_144 = value_143.get()
                                                                    _stmt_stack[-1].append(value_144)
                                                                    value_145 = (value_144._fields[2].get() if value_144._addressed & (1 << 2) else value_144._fields[2])
                                                                    if value_142 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_146 = value_142.invoke(4.0, value_145, "", "")
                                                                    _stmt_stack[-1].append(value_146)
                                                                    local_t2p_l21381_4b45b50a1b_146 = value_146
                                                                    _roots.scopes[-1].append(local_t2p_l21381_4b45b50a1b_146)
                                                                with _roots.heap.statement_context:
                                                                    value_148 = local_t2p_l21381_4b45b50a1b_146
                                                                    if value_148 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_149 = value_148.get()
                                                                    _stmt_stack[-1].append(value_149)
                                                                    value_150 = (value_149._fields[0].get() if value_149._addressed & (1 << 0) else value_149._fields[0])
                                                                    value_151 = value_150 == 0.0
                                                                    if value_151:
                                                                        with _roots.heap.statement_context:
                                                                            value_152 = local_t2p_l21372_407e80d58a_12.get()
                                                                            _stmt_stack[-1].append(value_152)
                                                                            if value_152 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_153 = value_152.get()
                                                                            _stmt_stack[-1].append(value_153)
                                                                            value_154 = local_t2p_l21376_3c56d79d41_45.get()
                                                                            _stmt_stack[-1].append(value_154)
                                                                            value_155 = value_153.capacity
                                                                            try:
                                                                                value_153.cells.append(_Cell(value_154))
                                                                                value_156 = len(value_153.cells)
                                                                                value_153.capacity = value_155 if value_156 <= value_155 else max(value_156, max(1, value_155 * 2))
                                                                                if value_153.capacity != value_155:
                                                                                    value_153.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_157 = local_t2p_l21381_4b45b50a1b_146
                                                                    if value_157 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_158 = value_157.get()
                                                                    _stmt_stack[-1].append(value_158)
                                                                    value_159 = (value_158._fields[0].get() if value_158._addressed & (1 << 0) else value_158._fields[0])
                                                                    value_160 = value_159 == 1.0
                                                                    if value_160:
                                                                        try:
                                                                            local_t2p_l21378_e2a7f71dfa_89.value = "message"
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            value_161 = local_t2p_l21381_4b45b50a1b_146
                                                                            if value_161 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_162 = value_161.get()
                                                                            value_163 = (value_162._fields[1].get() if value_162._addressed & (1 << 1) else value_162._fields[1])
                                                                            local_t2p_l21379_af96b97f2b_90.value = value_163
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_164 = local_t2p_l21381_4b45b50a1b_146
                                                                    if value_164 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_165 = value_164.get()
                                                                    _stmt_stack[-1].append(value_165)
                                                                    value_166 = (value_165._fields[0].get() if value_165._addressed & (1 << 0) else value_165._fields[0])
                                                                    value_167 = value_166 == 3.0
                                                                    if value_167:
                                                                        try:
                                                                            local_t2p_l21378_e2a7f71dfa_89.value = "close"
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_168 = local_t2p_l21376_3c56d79d41_45.get()
                                                                _stmt_stack[-1].append(value_168)
                                                                if value_168 is None:
                                                                    raise PortableFault(1, None)
                                                                value_169 = value_168.get()
                                                                _stmt_stack[-1].append(value_169)
                                                                value_170 = (value_169._fields[5].get() if value_169._addressed & (1 << 5) else value_169._fields[5])
                                                                if value_170:
                                                                    with _roots.heap.statement_context:
                                                                        value_171 = local_t2p_l21373_6cea36b939_28.get()
                                                                        _stmt_stack[-1].append(value_171)
                                                                        if value_171 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_172 = value_171.get()
                                                                        _stmt_stack[-1].append(value_172)
                                                                        value_173 = 0.0
                                                                        if math.isnan(value_173):
                                                                            value_173 = 0
                                                                        elif math.isinf(value_173):
                                                                            value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                                                                        else:
                                                                            value_173 = int(value_173)
                                                                        value_174 = int(value_173) & ((1 << 64) - 1)
                                                                        if value_174 < 0 or value_174 >= len(value_172.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_175 = value_172.cells[value_174].get()
                                                                        _stmt_stack[-1].append(value_175)
                                                                        if value_175 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_176 = value_175.get()
                                                                        _stmt_stack[-1].append(value_176)
                                                                        value_177 = (value_176._fields[0].get() if value_176._addressed & (1 << 0) else value_176._fields[0])
                                                                        _stmt_stack[-1].append(value_177)
                                                                        value_178 = local_t2p_l21376_3c56d79d41_45.get()
                                                                        _stmt_stack[-1].append(value_178)
                                                                        if value_178 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_179 = value_178.get()
                                                                        _stmt_stack[-1].append(value_179)
                                                                        value_180 = (value_179._fields[2].get() if value_179._addressed & (1 << 2) else value_179._fields[2])
                                                                        if value_177 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_181 = value_177.invoke(5.0, value_180, "", "")
                                                                        _stmt_stack[-1].append(value_181)
                                                                    try:
                                                                        local_t2p_l21378_e2a7f71dfa_89.value = "close"
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                else:
                                                                    pass
                                        value_98()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_182 = local_t2p_l21369_ddc87840fa_0.get()
                                    _stmt_stack[-1].append(value_182)
                                    if value_182 is None:
                                        raise PortableFault(1, None)
                                    value_183 = value_182.get()
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = (value_183._fields[3].get() if value_183._addressed & (1 << 3) else value_183._fields[3])
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = local_t2p_l21376_3c56d79d41_45.get()
                                    _stmt_stack[-1].append(value_186)
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _storage._copy_722c8d56560652(value_188, False)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_185, value_190)
                                    _stmt_stack[-1].append(value_191)
                                    local_t2p_l21382_cd811463d7_191 = value_191
                                    _roots.scopes[-1].append(local_t2p_l21382_cd811463d7_191)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_193 = local_t2p_l21378_e2a7f71dfa_89.get()
                                    value_194 = value_193 == "open"
                                    value_195 = value_194
                                    if not value_194:
                                        value_196 = local_t2p_l21378_e2a7f71dfa_89.get()
                                        value_197 = value_196 == "message"
                                        value_195 = value_197
                                    if value_195:
                                        def value_198():
                                            nonlocal local_t2p_l21374_e0b8597911_34, local_t2p_l21375_3ff8842c99_35
                                            with _roots.heap.statement_context:
                                                value_199 = local_t2p_l21372_407e80d58a_12.get()
                                                _stmt_stack[-1].append(value_199)
                                                if value_199 is None:
                                                    raise PortableFault(1, None)
                                                value_200 = value_199.get()
                                                _stmt_stack[-1].append(value_200)
                                                value_201 = local_t2p_l21376_3c56d79d41_45.get()
                                                _stmt_stack[-1].append(value_201)
                                                value_202 = value_200.capacity
                                                try:
                                                    value_200.cells.append(_Cell(value_201))
                                                    value_203 = len(value_200.cells)
                                                    value_200.capacity = value_202 if value_203 <= value_202 else max(value_203, max(1, value_202 * 2))
                                                    if value_200.capacity != value_202:
                                                        value_200.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_198()
                                    else:
                                        def value_204():
                                            nonlocal local_t2p_l21374_e0b8597911_34, local_t2p_l21375_3ff8842c99_35
                                            try:
                                                value_205 = None
                                                try:
                                                    value_207 = local_t2p_l21376_3c56d79d41_45.get()
                                                    if value_207 is None:
                                                        raise PortableFault(1, None)
                                                    value_208 = value_207.get()
                                                    value_206 = value_208
                                                except PortableFault as value_209:
                                                    value_205 = value_209
                                                    value_206 = None
                                                if value_205 is not None:
                                                    raise value_205
                                                value_206._cell(1).value = 3.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_204()
                                _stmt_stack.append([])
                                try:
                                    value_210 = local_t2p_l21369_ddc87840fa_0.get()
                                    _stmt_stack[-1].append(value_210)
                                    if value_210 is None:
                                        raise PortableFault(1, None)
                                    value_211 = value_210.get()
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = (value_211._fields[3].get() if value_211._addressed & (1 << 3) else value_211._fields[3])
                                    _stmt_stack[-1].append(value_212)
                                    if value_212 is None:
                                        raise PortableFault(1, None)
                                    value_213 = value_212.get()
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = (value_213._fields[6].get() if value_213._addressed & (1 << 6) else value_213._fields[6])
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = local_t2p_l21369_ddc87840fa_0.get()
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = local_t2p_l21376_3c56d79d41_45.get()
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell(value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _roots.keep(local_t2p_l21378_e2a7f71dfa_89)
                                    value_220 = _Cell(value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _roots.keep(local_t2p_l21379_af96b97f2b_90)
                                    value_222 = _Cell(value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = local_t2p_l21382_cd811463d7_191
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    def value_225(capture0, capture1, capture2, capture3, capture4):
                                        def invoke():
                                            return fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75(state, capture0, capture1, capture2, capture3, capture4)
                                        def clone():
                                            value_226 = capture0.get()
                                            value_227 = _Cell(value_226)
                                            value_228 = capture1.get()
                                            value_229 = _Cell(value_228)
                                            value_230 = capture2.get()
                                            value_231 = _Cell(value_230)
                                            value_232 = capture3.get()
                                            value_233 = _Cell(value_232)
                                            value_234 = capture4.get()
                                            value_235 = _Cell(value_234)
                                            return value_225(value_227, value_229, value_231, value_233, value_235)
                                        return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75), (state, capture0, capture1, capture2, capture3, capture4,))
                                    value_236 = _roots.keep(value_225(value_216, value_218, value_220, value_222, value_224))
                                    if value_214 is None:
                                        raise PortableFault(1, None)
                                    value_237 = value_214.invoke(value_236)
                                    _stmt_stack[-1].append(value_237)
                                except (_Return, _Thrown) as _stmt_error:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_238 = local_t2p_l21375_3ff8842c99_35
                                value_239 = value_238 + 1.0
                                local_t2p_l21375_3ff8842c99_35 = value_239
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

_linked_fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13 = False
def fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13(state, local_t2p_l21383_f5e300d3df_0, local_t2p_l21384_83f4b889e8_1, local_t2p_l21385_eec35871b5_2):
    "Generated function: fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13"
    global _linked_fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13, unit_276a81d31fb4, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13 = True
    with state._heap.frame(state, (local_t2p_l21383_f5e300d3df_0, local_t2p_l21384_83f4b889e8_1, local_t2p_l21385_eec35871b5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21383_f5e300d3df_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("location")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l21386_c0dc0f7b0b_10 = value_10
                _roots.scopes[-1].append(local_t2p_l21386_c0dc0f7b0b_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l21384_83f4b889e8_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l21386_c0dc0f7b0b_10
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("href")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_19)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab(state, value_13, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l21387_35d2c2e1f4_23 = value_23
                _roots.scopes[-1].append(local_t2p_l21387_35d2c2e1f4_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l21387_35d2c2e1f4_23
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[11].get() if value_26._addressed & (1 << 11) else value_26._fields[11])
                value_28 = local_t2p_l21386_c0dc0f7b0b_10
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("origin")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_33)
                value_35 = value_27 != value_34
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l21387_35d2c2e1f4_23
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = (value_38._fields[6].get() if value_38._addressed & (1 << 6) else value_38._fields[6])
                    value_40 = value_39 != ""
                    value_36 = value_40
                value_41 = value_36
                if not value_36:
                    value_42 = local_t2p_l21387_35d2c2e1f4_23
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = (value_43._fields[7].get() if value_43._addressed & (1 << 7) else value_43._fields[7])
                    value_45 = value_44 != ""
                    value_41 = value_45
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_46 = _Cell("t2p: browser fetch outside the selected asset origin needs a real transport")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        _roots.operands[0].append(value_47)
                        return value_47
                    except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l21385_eec35871b5_2.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _storage._read_tag_722c8d56560652(value_48, _roots.operands[-1])
                value_50 = value_49 != 7
                value_51 = value_50
                if not value_50:
                    value_52 = local_t2p_l21385_eec35871b5_2.get()
                    _stmt_stack[-1].append(value_52)
                    value_53 = _storage._copy_722c8d56560652(value_52, False)
                    _stmt_stack[-1].append(value_53)
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = _Cell("method")
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_57)
                    value_59 = value_58 != "POST"
                    value_51 = value_59
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_60 = _Cell("t2p: document channel only admits POST requests")
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_60)
                        _stmt_stack[-1].append(value_61)
                        _roots.operands[0].append(value_61)
                        return value_61
                    except (_Return, _Thrown) as _stmt_error:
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
                value_62 = local_t2p_l21385_eec35871b5_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("signal")
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l21388_26181ffeb2_66 = value_66
                _roots.scopes[-1].append(local_t2p_l21388_26181ffeb2_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l21388_26181ffeb2_66
                value_69 = _storage._read_tag_722c8d56560652(value_68, _roots.operands[-1])
                value_70 = value_69 != 0
                value_71 = value_70
                if value_70:
                    value_72 = local_t2p_l21388_26181ffeb2_66
                    value_73 = _storage._read_tag_722c8d56560652(value_72, _roots.operands[-1])
                    value_74 = value_73 != 1
                    value_71 = value_74
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l21383_f5e300d3df_0.get()
                        _stmt_stack[-1].append(value_75)
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = (value_76._fields[3].get() if value_76._addressed & (1 << 3) else value_76._fields[3])
                        _stmt_stack[-1].append(value_77)
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = (value_78._fields[7].get() if value_78._addressed & (1 << 7) else value_78._fields[7])
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l21388_26181ffeb2_66
                        value_81 = _storage._copy_722c8d56560652(value_80, False)
                        _stmt_stack[-1].append(value_81)
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_82 = value_79.invoke(value_81, "Failed to execute 'fetch' on 'Window': ")
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_83 = _Vector([], 0)
                        local_t2p_l21389_b9d26f445b_83 = _roots.bind(_Cell(value_83))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_85 = _roots.keep(local_t2p_l21389_b9d26f445b_83)
                    value_86 = value_85
                local_t2p_l21390_6f39526935_86 = value_86
                _roots.scopes[-1].append(local_t2p_l21390_6f39526935_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = state.global_t2p_rt_browser_program_ts_documentReques_5390871ca0.get()
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l21383_f5e300d3df_0.get()
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l21390_6f39526935_86
                if not isinstance(value_88, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_88.check(state._heap, value_89, 1, "t2p: invalid weak-table handle")
                value_91 = _roots.keep(value_88.entries.get(id(value_89)))
                if value_91 is None:
                    value_92 = value_90
                else:
                    value_92 = value_91[1]
                value_93 = _roots.keep(value_92)
                local_t2p_l21391_d76439e837_93 = value_93
                _roots.scopes[-1].append(local_t2p_l21391_d76439e837_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_95)
                local_t2p_l21392_db8dcca670_95 = value_95
                _roots.scopes[-1].append(local_t2p_l21392_db8dcca670_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_97 = local_t2p_l21385_eec35871b5_2.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _storage._copy_722c8d56560652(value_97, False)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("body")
                _stmt_stack[-1].append(value_100)
                value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, value_100)
                _stmt_stack[-1].append(value_101)
                local_t2p_l21393_19b0ff969b_101 = value_101
                _roots.scopes[-1].append(local_t2p_l21393_19b0ff969b_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l21393_19b0ff969b_101
                value_104 = _storage._read_tag_722c8d56560652(value_103, _roots.operands[-1])
                value_105 = value_104 != 4
                value_106 = value_105
                if not value_105:
                    value_107 = local_t2p_l21387_35d2c2e1f4_23
                    if value_107 is None:
                        raise PortableFault(1, None)
                    value_108 = value_107.get()
                    _stmt_stack[-1].append(value_108)
                    value_109 = (value_108._fields[9].get() if value_108._addressed & (1 << 9) else value_108._fields[9])
                    value_110 = value_109 != ""
                    value_106 = value_110
                value_111 = value_106
                if not value_106:
                    value_112 = local_t2p_l21387_35d2c2e1f4_23
                    if value_112 is None:
                        raise PortableFault(1, None)
                    value_113 = value_112.get()
                    _stmt_stack[-1].append(value_113)
                    value_114 = (value_113._fields[10].get() if value_113._addressed & (1 << 10) else value_113._fields[10])
                    value_115 = value_114 != ""
                    value_111 = value_115
                if value_111:
                    _stmt_stack.append([])
                    try:
                        value_116 = _Cell("t2p: document RPC requires a plain path and a text payload")
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_116)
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
                value_118 = local_t2p_l21391_d76439e837_93
                if value_118 is None:
                    raise PortableFault(1, None)
                value_119 = value_118.get()
                _stmt_stack[-1].append(value_119)
                with _roots.heap.scope_context:
                    try:
                        value_120 = local_t2p_l21392_db8dcca670_95
                        value_121 = local_t2p_l21388_26181ffeb2_66
                        value_122 = _storage._copy_722c8d56560652(value_121, False)
                        value_123 = local_t2p_l21387_35d2c2e1f4_23
                        if value_123 is None:
                            raise PortableFault(1, None)
                        value_124 = value_123.get()
                        value_125 = (value_124._fields[8].get() if value_124._addressed & (1 << 8) else value_124._fields[8])
                        value_126 = local_t2p_l21393_19b0ff969b_101
                        if value_126.tag != 4:
                            raise PortableFault(1, None)
                        value_127 = value_126._read(0)
                        value_128 = Type_t2p_rt_browser_program_ts_DocumentReques_1eb87b9f78(value_120, value_122, value_125, value_127)
                        local_t2p_l21394_cff5a592f1_128 = _roots.bind(_Cell(value_128))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_130 = _roots.keep(local_t2p_l21394_cff5a592f1_128)
                    value_131 = value_130
                value_132 = value_119.capacity
                try:
                    value_119.cells.append(_Cell(value_131))
                    value_133 = len(value_119.cells)
                    value_119.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                    if value_119.capacity != value_132:
                        value_119.owner = object()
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
                value_134 = state.global_t2p_rt_browser_program_ts_documentReques_5390871ca0.get()
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l21383_f5e300d3df_0.get()
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l21391_d76439e837_93
                if not isinstance(value_134, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_134.check(state._heap, value_135, 1, "t2p: invalid weak-table handle")
                value_134.set_entry(value_135, value_136)
            except (_Return, _Thrown) as _stmt_error:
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
                value_137 = local_t2p_l21392_db8dcca670_95
                if value_137 is None:
                    raise PortableFault(1, None)
                value_138 = value_137.get()
                value_139 = (value_138._fields[0].get() if value_138._addressed & (1 << 0) else value_138._fields[0])
                value_140 = _storage._copy_722c8d56560652(value_139, False)
                _roots.operands[0].append(value_140)
                return value_140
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

def fn_t2p_rt_browser_program_ts_documentRespon_c3c5ae6ec8(state, local_t2p_l21395_d76d780375_0) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_documentRespon_c3c5ae6ec8"
    with state._heap.frame(state, (local_t2p_l21395_d76d780375_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l21396_eff7a13d3e_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l21396_eff7a13d3e_2)
                    value_5 = value_4
                local_t2p_l21397_0d21b1be12_5 = value_5
                _roots.scopes[-1].append(local_t2p_l21397_0d21b1be12_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_browser_program_ts_documentReques_5390871ca0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l21395_d76d780375_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21397_0d21b1be12_5
                if not isinstance(value_7, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                value_10 = _roots.keep(value_7.entries.get(id(value_8)))
                if value_10 is None:
                    value_11 = value_9
                else:
                    value_11 = value_10[1]
                value_12 = _roots.keep(value_11)
                local_t2p_l21398_2cb624ec51_12 = value_12
                _roots.scopes[-1].append(local_t2p_l21398_2cb624ec51_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l21395_d76d780375_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[13].get() if value_15._addressed & (1 << 13) else value_15._fields[13])
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
                value_19 = value_18
                if not value_18:
                    value_20 = local_t2p_l21398_2cb624ec51_12
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = value_24 == 0.0
                    value_19 = value_25
                if value_19:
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
            try:
                value_26 = local_t2p_l21398_2cb624ec51_12
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = 0.0
                if math.isnan(value_28):
                    value_28 = 0
                elif math.isinf(value_28):
                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                else:
                    value_28 = int(value_28)
                value_29 = int(value_28) & ((1 << 64) - 1)
                if value_29 < 0 or value_29 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_30 = value_27.cells[value_29].get()
                local_t2p_l21399_977f763e26_30 = value_30
                _roots.scopes[-1].append(local_t2p_l21399_977f763e26_30)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l21400_da57b0a01c_31 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_33 = local_t2p_l21400_da57b0a01c_31
                            value_34 = local_t2p_l21398_2cb624ec51_12
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            value_36 = len(value_35.cells)
                            value_37 = int(value_36) & ((1 << 64) - 1)
                            value_38 = float(value_37)
                            value_39 = value_33 < value_38
                            value_40 = value_39
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_40:
                            break
                        try:
                            try:
                                value_41 = None
                                try:
                                    value_43 = local_t2p_l21398_2cb624ec51_12
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    value_42 = value_44
                                except PortableFault as value_45:
                                    value_41 = value_45
                                    value_42 = None
                                value_46 = local_t2p_l21400_da57b0a01c_31
                                value_47 = value_46 - 1.0
                                value_48 = value_47
                                if math.isnan(value_48):
                                    value_48 = 0
                                elif math.isinf(value_48):
                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                else:
                                    value_48 = int(value_48)
                                value_49 = int(value_48) & ((1 << 64) - 1)
                                value_50 = local_t2p_l21398_2cb624ec51_12
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                value_52 = local_t2p_l21400_da57b0a01c_31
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
                                if value_41 is not None:
                                    raise value_41
                                if value_49 < 0 or value_49 >= len(value_42.cells):
                                    raise PortableFault(1, None)
                                value_42.cells[value_49].value = value_55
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
                                value_56 = local_t2p_l21400_da57b0a01c_31
                                value_57 = value_56 + 1.0
                                local_t2p_l21400_da57b0a01c_31 = value_57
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
                value_58 = local_t2p_l21398_2cb624ec51_12
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _stmt_stack[-1].append(value_59)
                value_60 = len(value_59.cells)
                value_61 = int(value_60) & ((1 << 64) - 1)
                value_62 = value_61 > 0
                if value_62:
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l21398_2cb624ec51_12
                        value_64 = local_t2p_l21398_2cb624ec51_12
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = len(value_65.cells)
                        value_67 = int(value_66) & ((1 << 64) - 1)
                        value_68 = value_67 - 1
                        value_69 = int(value_68) & ((1 << 64) - 1)
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_70 = value_63.get()
                        _stmt_stack[-1].append(value_70)
                        if value_69 < 0 or value_69 > len(value_70.cells):
                            raise PortableFault(1, None)
                        for value_71 in value_70.cells[value_69:]:
                            value_71.clear()
                        del value_70.cells[value_69:]
                    except (_Return, _Thrown) as _stmt_error:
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
                value_72 = local_t2p_l21395_d76d780375_0.get()
                _stmt_stack[-1].append(value_72)
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = (value_73._fields[3].get() if value_73._addressed & (1 << 3) else value_73._fields[3])
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = (value_75._fields[6].get() if value_75._addressed & (1 << 6) else value_75._fields[6])
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l21395_d76d780375_0.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l21399_977f763e26_30
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                def value_81(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d(state, capture0, capture1)
                    def clone():
                        value_82 = capture0.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture1.get()
                        value_85 = _Cell(value_84)
                        return value_81(value_83, value_85)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d), (state, capture0, capture1,))
                value_86 = _roots.keep(value_81(value_78, value_80))
                if value_76 is None:
                    raise PortableFault(1, None)
                value_87 = value_76.invoke(value_86)
                _stmt_stack[-1].append(value_87)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_program_ts_t2p_static_fn__1c0780f4f4(state) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__1c0780f4f4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93(state, local_t2p_l21401_1726a0c3ce_0):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93, unit_5f1acd6a945c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93 = True
    with state._heap.frame(state, (local_t2p_l21401_1726a0c3ce_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21401_1726a0c3ce_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21401_1726a0c3ce_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02(state, local_t2p_l21402_4ec559f274_0, local_t2p_l21403_03cafd37b3_1, local_t2p_l21404_c6a2456040_2, local_t2p_l21405_c717dcc750_3, local_t2p_l21406_6fb92ab8f5_4, local_t2p_l21407_e3eda049bd_5) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02 = True
    with state._heap.frame(state, (local_t2p_l21402_4ec559f274_0, local_t2p_l21403_03cafd37b3_1, local_t2p_l21404_c6a2456040_2, local_t2p_l21405_c717dcc750_3, local_t2p_l21406_6fb92ab8f5_4, local_t2p_l21407_e3eda049bd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l21403_03cafd37b3_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_11 == 0.0
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l21402_4ec559f274_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[13].get() if value_15._addressed & (1 << 13) else value_15._fields[13])
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
                    value_13 = value_18
                if value_13:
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
            with _roots.heap.statement_context:
                try:
                    value_19 = local_t2p_l21405_c717dcc750_3.get()
                    local_t2p_l21408_0333de8b45_19 = value_19
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l21408_0333de8b45_19
                            value_22 = local_t2p_l21404_c6a2456040_2.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = len(value_25.cells)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            value_28 = float(value_27)
                            value_29 = value_21 < value_28
                            value_30 = value_29
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_30:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l21404_c6a2456040_2.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l21408_0333de8b45_19
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_32, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    local_t2p_l21409_6ed9f564c9_35 = value_35
                                    _roots.scopes[-1].append(local_t2p_l21409_6ed9f564c9_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l21409_6ed9f564c9_35
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                                    value_40 = value_39 != "script"
                                    value_41 = value_40
                                    if not value_40:
                                        value_42 = local_t2p_l21409_6ed9f564c9_35
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                                        value_45 = value_44 != "http://www.w3.org/1999/xhtml"
                                        value_41 = value_45
                                    if value_41:
                                        def value_46():
                                            nonlocal local_t2p_l21408_0333de8b45_19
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
                                        value_46()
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
                                    local_t2p_l21410_268b0990fb_46 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l21411_7ec8e83c68_47 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_49 = local_t2p_l21411_7ec8e83c68_47
                                                value_50 = local_t2p_l21406_6fb92ab8f5_4.get()
                                                if value_50 is None:
                                                    raise PortableFault(1, None)
                                                value_51 = value_50.get()
                                                value_52 = len(value_51.cells)
                                                value_53 = int(value_52) & ((1 << 64) - 1)
                                                value_54 = float(value_53)
                                                value_55 = value_49 < value_54
                                                value_56 = value_55
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_56:
                                                break
                                            try:
                                                def value_57():
                                                    nonlocal local_t2p_l21408_0333de8b45_19, local_t2p_l21410_268b0990fb_46, local_t2p_l21411_7ec8e83c68_47
                                                    with _roots.heap.statement_context:
                                                        value_58 = local_t2p_l21406_6fb92ab8f5_4.get()
                                                        _stmt_stack[-1].append(value_58)
                                                        if value_58 is None:
                                                            raise PortableFault(1, None)
                                                        value_59 = value_58.get()
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = local_t2p_l21411_7ec8e83c68_47
                                                        value_61 = value_60
                                                        if math.isnan(value_61):
                                                            value_61 = 0
                                                        elif math.isinf(value_61):
                                                            value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                                        else:
                                                            value_61 = int(value_61)
                                                        value_62 = int(value_61) & ((1 << 64) - 1)
                                                        if value_62 < 0 or value_62 >= len(value_59.cells):
                                                            raise PortableFault(1, None)
                                                        value_63 = value_59.cells[value_62].get()
                                                        value_64 = local_t2p_l21408_0333de8b45_19
                                                        value_65 = value_63 == value_64
                                                        if value_65:
                                                            try:
                                                                local_t2p_l21410_268b0990fb_46 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            pass
                                                value_57()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_66():
                                                    nonlocal local_t2p_l21408_0333de8b45_19, local_t2p_l21410_268b0990fb_46, local_t2p_l21411_7ec8e83c68_47
                                                    try:
                                                        value_67 = local_t2p_l21411_7ec8e83c68_47
                                                        value_68 = value_67 + 1.0
                                                        local_t2p_l21411_7ec8e83c68_47 = value_68
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_66()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l21410_268b0990fb_46
                                    if value_69:
                                        def value_70():
                                            nonlocal local_t2p_l21408_0333de8b45_19, local_t2p_l21410_268b0990fb_46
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
                                        value_70()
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
                                    value_71 = local_t2p_l21409_6ed9f564c9_35
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    value_73 = (value_72._fields[5].get() if value_72._addressed & (1 << 5) else value_72._fields[5])
                                    local_t2p_l21412_2b4a6179f9_73 = value_73
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_75 = local_t2p_l21412_2b4a6179f9_73
                                            value_76 = value_75 > 0.0
                                            value_77 = value_76
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_77:
                                            break
                                        try:
                                            def value_78():
                                                nonlocal local_t2p_l21408_0333de8b45_19, local_t2p_l21410_268b0990fb_46, local_t2p_l21412_2b4a6179f9_73
                                                with _roots.heap.statement_context:
                                                    value_79 = local_t2p_l21404_c6a2456040_2.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = local_t2p_l21412_2b4a6179f9_73
                                                    value_82 = _Cell(value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_80, value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    if value_83 is None:
                                                        raise PortableFault(1, None)
                                                    value_84 = value_83.get()
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = (value_84._fields[5].get() if value_84._addressed & (1 << 5) else value_84._fields[5])
                                                    local_t2p_l21412_2b4a6179f9_73 = value_85
                                            value_78()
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
                                    value_86 = local_t2p_l21412_2b4a6179f9_73
                                    value_87 = value_86 != 0.0
                                    if value_87:
                                        def value_88():
                                            nonlocal local_t2p_l21408_0333de8b45_19, local_t2p_l21410_268b0990fb_46, local_t2p_l21412_2b4a6179f9_73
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
                                        value_88()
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
                                    value_89 = local_t2p_l21404_c6a2456040_2.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = local_t2p_l21408_0333de8b45_19
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("src")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_90, value_92, value_93)
                                    _stmt_stack[-1].append(value_94)
                                    local_t2p_l21413_1b55c1e252_94 = value_94
                                    _roots.scopes[-1].append(local_t2p_l21413_1b55c1e252_94)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l21404_c6a2456040_2.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l21408_0333de8b45_19
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell("type")
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_97, value_99, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    local_t2p_l21414_d9773fd818_101 = value_101
                                    _roots.scopes[-1].append(local_t2p_l21414_d9773fd818_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l21413_1b55c1e252_94
                                    value_104 = _storage._read_tag_722c8d56560652(value_103, _roots.operands[-1])
                                    value_105 = value_104 != 4
                                    if value_105:
                                        def value_106():
                                            nonlocal local_t2p_l21408_0333de8b45_19, local_t2p_l21410_268b0990fb_46, local_t2p_l21412_2b4a6179f9_73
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
                                        value_106()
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
                                    value_107 = local_t2p_l21414_d9773fd818_101
                                    value_108 = _storage._read_tag_722c8d56560652(value_107, _roots.operands[-1])
                                    value_109 = value_108 == 4
                                    value_110 = value_109
                                    if value_109:
                                        value_111 = local_t2p_l21414_d9773fd818_101
                                        if value_111.tag != 4:
                                            raise PortableFault(1, None)
                                        value_112 = value_111._read(0)
                                        value_113 = value_112 != ""
                                        value_110 = value_113
                                    value_114 = value_110
                                    if value_110:
                                        value_115 = local_t2p_l21414_d9773fd818_101
                                        if value_115.tag != 4:
                                            raise PortableFault(1, None)
                                        value_116 = value_115._read(0)
                                        value_117 = value_116 != "text/javascript"
                                        value_114 = value_117
                                    if value_114:
                                        def value_118():
                                            nonlocal local_t2p_l21408_0333de8b45_19, local_t2p_l21410_268b0990fb_46, local_t2p_l21412_2b4a6179f9_73
                                            _stmt_stack.append([])
                                            try:
                                                value_119 = _Cell("t2p: script type requires its original loading policy")
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_119)
                                                _stmt_stack[-1].append(value_120)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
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
                                        value_118()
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
                                    value_121 = local_t2p_l21413_1b55c1e252_94
                                    if value_121.tag != 4:
                                        raise PortableFault(1, None)
                                    value_122 = value_121._read(0)
                                    local_t2p_l21415_6eb5642183_122 = value_122
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_124 = local_t2p_l21406_6fb92ab8f5_4.get()
                                    _stmt_stack[-1].append(value_124)
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = local_t2p_l21408_0333de8b45_19
                                    value_127 = value_125.capacity
                                    try:
                                        value_125.cells.append(_Cell(value_126))
                                        value_128 = len(value_125.cells)
                                        value_125.capacity = value_127 if value_128 <= value_127 else max(value_128, max(1, value_127 * 2))
                                        if value_125.capacity != value_127:
                                            value_125.owner = object()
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
                                    local_t2p_l21416_8afc8f2332_128 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l21417_99921780f2_129 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_131 = local_t2p_l21417_99921780f2_129
                                                value_132 = local_t2p_l21403_03cafd37b3_1.get()
                                                if value_132 is None:
                                                    raise PortableFault(1, None)
                                                value_133 = value_132.get()
                                                value_134 = len(value_133.cells)
                                                value_135 = int(value_134) & ((1 << 64) - 1)
                                                value_136 = float(value_135)
                                                value_137 = value_131 < value_136
                                                value_138 = value_137
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_138:
                                                break
                                            try:
                                                def value_139():
                                                    nonlocal local_t2p_l21408_0333de8b45_19, local_t2p_l21410_268b0990fb_46, local_t2p_l21412_2b4a6179f9_73, local_t2p_l21415_6eb5642183_122, local_t2p_l21416_8afc8f2332_128, local_t2p_l21417_99921780f2_129
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_140 = local_t2p_l21403_03cafd37b3_1.get()
                                                            _stmt_stack[-1].append(value_140)
                                                            if value_140 is None:
                                                                raise PortableFault(1, None)
                                                            value_141 = value_140.get()
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = local_t2p_l21417_99921780f2_129
                                                            value_143 = value_142
                                                            if math.isnan(value_143):
                                                                value_143 = 0
                                                            elif math.isinf(value_143):
                                                                value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                                                            else:
                                                                value_143 = int(value_143)
                                                            value_144 = int(value_143) & ((1 << 64) - 1)
                                                            if value_144 < 0 or value_144 >= len(value_141.cells):
                                                                raise PortableFault(1, None)
                                                            value_145 = value_141.cells[value_144].get()
                                                            _stmt_stack[-1].append(value_145)
                                                            if value_145 is None:
                                                                raise PortableFault(1, None)
                                                            value_146 = value_145.get()
                                                            _stmt_stack[-1].append(value_146)
                                                            value_147 = (value_146._fields[0].get() if value_146._addressed & (1 << 0) else value_146._fields[0])
                                                            value_148 = local_t2p_l21415_6eb5642183_122
                                                            value_149 = value_147 != value_148
                                                            if value_149:
                                                                with _roots.heap.statement_context:
                                                                    raise _Continue()
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l21418_32f8420281_149 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_151 = local_t2p_l21418_32f8420281_149
                                                                        value_152 = local_t2p_l21407_e3eda049bd_5.get()
                                                                        if value_152 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_153 = value_152.get()
                                                                        value_154 = len(value_153.cells)
                                                                        value_155 = int(value_154) & ((1 << 64) - 1)
                                                                        value_156 = float(value_155)
                                                                        value_157 = value_151 < value_156
                                                                        value_158 = value_157
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_158:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_159 = local_t2p_l21407_e3eda049bd_5.get()
                                                                            _stmt_stack[-1].append(value_159)
                                                                            if value_159 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_160 = value_159.get()
                                                                            _stmt_stack[-1].append(value_160)
                                                                            value_161 = local_t2p_l21418_32f8420281_149
                                                                            value_162 = value_161
                                                                            if math.isnan(value_162):
                                                                                value_162 = 0
                                                                            elif math.isinf(value_162):
                                                                                value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                                                                            else:
                                                                                value_162 = int(value_162)
                                                                            value_163 = int(value_162) & ((1 << 64) - 1)
                                                                            if value_163 < 0 or value_163 >= len(value_160.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_164 = value_160.cells[value_163].get()
                                                                            value_165 = local_t2p_l21415_6eb5642183_122
                                                                            value_166 = value_164 == value_165
                                                                            if value_166:
                                                                                with _roots.heap.statement_context:
                                                                                    value_167 = _Cell("t2p: repeated script evaluation requires a fresh script instance")
                                                                                    _stmt_stack[-1].append(value_167)
                                                                                    value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_167)
                                                                                    _stmt_stack[-1].append(value_168)
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Return(False)
                                                                            else:
                                                                                pass
                                                                    except _Continue:
                                                                        pass
                                                                    except _Break:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_169 = local_t2p_l21418_32f8420281_149
                                                                            value_170 = value_169 + 1.0
                                                                            local_t2p_l21418_32f8420281_149 = value_170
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
                                                            value_171 = local_t2p_l21407_e3eda049bd_5.get()
                                                            _stmt_stack[-1].append(value_171)
                                                            if value_171 is None:
                                                                raise PortableFault(1, None)
                                                            value_172 = value_171.get()
                                                            _stmt_stack[-1].append(value_172)
                                                            value_173 = local_t2p_l21415_6eb5642183_122
                                                            value_174 = value_172.capacity
                                                            try:
                                                                value_172.cells.append(_Cell(value_173))
                                                                value_175 = len(value_172.cells)
                                                                value_172.capacity = value_174 if value_175 <= value_174 else max(value_175, max(1, value_174 * 2))
                                                                if value_172.capacity != value_174:
                                                                    value_172.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                        try:
                                                            value_176 = local_t2p_l21403_03cafd37b3_1.get()
                                                            if value_176 is None:
                                                                raise PortableFault(1, None)
                                                            value_177 = value_176.get()
                                                            value_178 = local_t2p_l21417_99921780f2_129
                                                            value_179 = value_178
                                                            if math.isnan(value_179):
                                                                value_179 = 0
                                                            elif math.isinf(value_179):
                                                                value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                                                            else:
                                                                value_179 = int(value_179)
                                                            value_180 = int(value_179) & ((1 << 64) - 1)
                                                            if value_180 < 0 or value_180 >= len(value_177.cells):
                                                                raise PortableFault(1, None)
                                                            value_181 = value_177.cells[value_180].get()
                                                            if value_181 is None:
                                                                raise PortableFault(1, None)
                                                            value_182 = value_181.get()
                                                            value_183 = (value_182._fields[1].get() if value_182._addressed & (1 << 1) else value_182._fields[1])
                                                            local_t2p_l21419_e41866cd17_183 = value_183
                                                            _roots.scopes[-1].append(local_t2p_l21419_e41866cd17_183)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_185 = local_t2p_l21402_4ec559f274_0.get()
                                                            _stmt_stack[-1].append(value_185)
                                                            if value_185 is None:
                                                                raise PortableFault(1, None)
                                                            value_186 = value_185.get()
                                                            _stmt_stack[-1].append(value_186)
                                                            value_187 = (value_186._fields[3].get() if value_186._addressed & (1 << 3) else value_186._fields[3])
                                                            _stmt_stack[-1].append(value_187)
                                                            if value_187 is None:
                                                                raise PortableFault(1, None)
                                                            value_188 = value_187.get()
                                                            _stmt_stack[-1].append(value_188)
                                                            value_189 = (value_188._fields[6].get() if value_188._addressed & (1 << 6) else value_188._fields[6])
                                                            _stmt_stack[-1].append(value_189)
                                                            value_190 = local_t2p_l21419_e41866cd17_183
                                                            value_191 = _Cell(value_190)
                                                            _stmt_stack[-1].append(value_191)
                                                            def value_192(capture0):
                                                                def invoke():
                                                                    return fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93(state, capture0)
                                                                def clone():
                                                                    value_193 = capture0.get()
                                                                    value_194 = _Cell(value_193)
                                                                    return value_192(value_194)
                                                                return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93), (state, capture0,))
                                                            value_195 = _roots.keep(value_192(value_191))
                                                            if value_189 is None:
                                                                raise PortableFault(1, None)
                                                            value_196 = value_189.invoke(value_195)
                                                            _stmt_stack[-1].append(value_196)
                                                        try:
                                                            local_t2p_l21416_8afc8f2332_128 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                value_139()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_197():
                                                    nonlocal local_t2p_l21408_0333de8b45_19, local_t2p_l21410_268b0990fb_46, local_t2p_l21412_2b4a6179f9_73, local_t2p_l21415_6eb5642183_122, local_t2p_l21416_8afc8f2332_128, local_t2p_l21417_99921780f2_129
                                                    try:
                                                        value_198 = local_t2p_l21417_99921780f2_129
                                                        value_199 = value_198 + 1.0
                                                        local_t2p_l21417_99921780f2_129 = value_199
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_197()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_200 = local_t2p_l21402_4ec559f274_0.get()
                                    _stmt_stack[-1].append(value_200)
                                    if value_200 is None:
                                        raise PortableFault(1, None)
                                    value_201 = value_200.get()
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = (value_201._fields[3].get() if value_201._addressed & (1 << 3) else value_201._fields[3])
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = local_t2p_l21402_4ec559f274_0.get()
                                    _stmt_stack[-1].append(value_204)
                                    if value_204 is None:
                                        raise PortableFault(1, None)
                                    value_205 = value_204.get()
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = (value_205._fields[1].get() if value_205._addressed & (1 << 1) else value_205._fields[1])
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = local_t2p_l21408_0333de8b45_19
                                    value_209 = _Cell(value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_207, value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = local_t2p_l21416_8afc8f2332_128
                                    if value_212:
                                        value_213 = "load"
                                    else:
                                        value_213 = "error"
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d(state, value_203, value_211, value_214)
                                except (_Return, _Thrown) as _stmt_error:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_216 = local_t2p_l21408_0333de8b45_19
                                value_217 = value_216 + 1.0
                                local_t2p_l21408_0333de8b45_19 = value_217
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9(state, local_t2p_l21420_a3448725ae_0, local_t2p_l21421_ea375ecfcd_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9, unit_afafec92a2a5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9 = True
    with state._heap.frame(state, (local_t2p_l21420_a3448725ae_0, local_t2p_l21421_ea375ecfcd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l21422_39ae454452_2 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l21423_d1bc24abc2_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l21423_d1bc24abc2_3
                            value_6 = local_t2p_l21421_ea375ecfcd_1.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_5 < value_10
                            value_12 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_12:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l21422_39ae454452_2
                                value_14 = local_t2p_l21423_d1bc24abc2_3
                                value_15 = value_14 == 0.0
                                if value_15:
                                    value_16 = ""
                                else:
                                    value_16 = " "
                                value_17 = local_t2p_l21421_ea375ecfcd_1.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l21423_d1bc24abc2_3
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
                                _stmt_stack[-1].append(value_22)
                                value_23 = _storage._copy_722c8d56560652(value_22, False)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7(state, value_24)
                                value_26 = value_16 + value_25
                                value_27 = value_13 + value_26
                                local_t2p_l21422_39ae454452_2 = value_27
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_28 = local_t2p_l21423_d1bc24abc2_3
                                value_29 = value_28 + 1.0
                                local_t2p_l21423_d1bc24abc2_3 = value_29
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
                value_30 = local_t2p_l21421_ea375ecfcd_1.get()
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = len(value_31.cells)
                value_33 = int(value_32) & ((1 << 64) - 1)
                value_34 = float(value_33)
                value_35 = value_34 > 0.0
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l21422_39ae454452_2
                        value_37 = value_36 + "\n"
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostStderrText_62_3b67e0ecf3(state, value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_program_ts_t2p_static_fn__fc2d3cb3f0(state, local_t2p_l21424_ffb32202ab_0, local_t2p_l21425_6b4b5488a9_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__fc2d3cb3f0"
    with state._heap.frame(state, (local_t2p_l21424_ffb32202ab_0, local_t2p_l21425_6b4b5488a9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_program_ts_t2p_static_fn__6242ef5e56(state, local_t2p_l21426_fc1fcb1897_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__6242ef5e56"
    with state._heap.frame(state, (local_t2p_l21426_fc1fcb1897_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94(state, local_t2p_l21427_efbd7ad37e_0, local_t2p_l21428_f4f4bee3ac_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94 = True
    with state._heap.frame(state, (local_t2p_l21427_efbd7ad37e_0, local_t2p_l21428_f4f4bee3ac_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21427_efbd7ad37e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l21428_f4f4bee3ac_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsWithBrowserGlobal_26_c402595b91(state, value_5, value_7)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb(state, local_t2p_l21429_c0d12af90b_0):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb = True
    with state._heap.frame(state, (local_t2p_l21429_c0d12af90b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21429_c0d12af90b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21429_c0d12af90b_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l21429_c0d12af90b_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l21429_c0d12af90b_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_12)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932(state, local_t2p_l21430_ea663528f6_0, local_t2p_l21431_c34a3dd887_1, local_t2p_l21432_2da5ede32c_2):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932, unit_a3f5c78ce292, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932 = True
    with state._heap.frame(state, (local_t2p_l21430_ea663528f6_0, local_t2p_l21431_c34a3dd887_1, local_t2p_l21432_2da5ede32c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21430_ea663528f6_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21431_c34a3dd887_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l21432_2da5ede32c_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_12, value_14, value_16)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d(state, local_t2p_l21433_c29df7ed7e_0, local_t2p_l21434_2116b44444_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d, unit_6ae9d39a37b1, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d = True
    with state._heap.frame(state, (local_t2p_l21433_c29df7ed7e_0, local_t2p_l21434_2116b44444_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21433_c29df7ed7e_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21433_c29df7ed7e_0.get()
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
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_8, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l21434_2116b44444_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534(state, local_t2p_l21435_7c5517f0be_0, local_t2p_l21436_f12b69e88d_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534 = True
    with state._heap.frame(state, (local_t2p_l21435_7c5517f0be_0, local_t2p_l21436_f12b69e88d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'URL': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289(state, local_t2p_l21437_6c6c09cae7_0, local_t2p_l21438_06b181f303_1, local_t2p_l21439_25467a9366_2):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289 = True
    with state._heap.frame(state, (local_t2p_l21437_6c6c09cae7_0, local_t2p_l21438_06b181f303_1, local_t2p_l21439_25467a9366_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21438_06b181f303_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: URL receiver missing")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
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
                value_9 = local_t2p_l21439_25467a9366_2.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_13 == 0.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Failed to construct 'URL': 1 argument required, but only 0 present.")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15)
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
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l21439_25467a9366_2.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = 0.0
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_21 = value_18.cells[value_20].get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_23)
                local_t2p_l21440_3e79f0bf20_24 = value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l21439_25467a9366_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(1.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l21441_a7fbc43339_29 = value_29
                _roots.scopes[-1].append(local_t2p_l21441_a7fbc43339_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l21440_3e79f0bf20_24
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l21441_a7fbc43339_29
                value_34 = _storage._read_tag_722c8d56560652(value_33, _roots.operands[-1])
                value_35 = value_34 == 0
                if value_35:
                    value_36 = ""
                else:
                    value_37 = local_t2p_l21441_a7fbc43339_29
                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_39)
                    value_36 = value_40
                value_41 = _Cell(value_36)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l21441_a7fbc43339_29
                value_43 = _storage._read_tag_722c8d56560652(value_42, _roots.operands[-1])
                value_44 = value_43 != 0
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab(state, value_32, value_41, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l21442_0343a6537a_46 = value_46
                _roots.scopes[-1].append(local_t2p_l21442_0343a6537a_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l21442_0343a6537a_46
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                value_51 = value_50 == ""
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = _Cell("Failed to construct 'URL': Invalid URL")
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_52)
                        _stmt_stack[-1].append(value_53)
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
                        value_54 = local_t2p_l21442_0343a6537a_46
                        value_55 = _Cell(value_54)
                        value_56 = _Vector([value_55], 1)
                        local_t2p_l21443_6b09423639_56 = _roots.bind(_Cell(value_56))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = _roots.keep(local_t2p_l21443_6b09423639_56)
                    value_59 = value_58
                local_t2p_l21444_183db28344_59 = value_59
                _roots.scopes[-1].append(local_t2p_l21444_183db28344_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l21437_6c6c09cae7_0.get()
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l21438_06b181f303_1.get()
                _stmt_stack[-1].append(value_62)
                if value_62.tag != 7:
                    raise PortableFault(1, None)
                value_63 = value_62._read(0)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l21444_183db28344_59
                if not isinstance(value_61, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_61.check(state._heap, value_63, 1, "t2p: invalid weak-table handle")
                value_61.set_entry(value_63, value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_65)
                _roots.operands[0].append(value_65)
                return value_65
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365(state, local_t2p_l21445_1fd9db155c_0, local_t2p_l21446_1a56c1e031_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365 = True
    with state._heap.frame(state, (local_t2p_l21445_1fd9db155c_0, local_t2p_l21446_1a56c1e031_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l21447_364a1d72d6_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l21447_364a1d72d6_3)
                    value_6 = value_5
                local_t2p_l21448_17fcd568bc_6 = value_6
                _roots.scopes[-1].append(local_t2p_l21448_17fcd568bc_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l21446_1a56c1e031_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l21445_1fd9db155c_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l21446_1a56c1e031_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l21448_17fcd568bc_6
                    if not isinstance(value_12, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
                    value_16 = _roots.keep(value_12.entries.get(id(value_14)))
                    if value_16 is None:
                        value_17 = value_15
                    else:
                        value_17 = value_16[1]
                    value_18 = _roots.keep(value_17)
                    value_11 = value_18
                else:
                    value_19 = local_t2p_l21448_17fcd568bc_6
                    value_11 = value_19
                local_t2p_l21449_eb8550b096_19 = value_11
                _roots.scopes[-1].append(local_t2p_l21449_eb8550b096_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l21449_eb8550b096_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = len(value_22.cells)
                value_24 = int(value_23) & ((1 << 64) - 1)
                value_25 = float(value_24)
                value_26 = value_25 == 0.0
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27)
                        _stmt_stack[-1].append(value_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l21449_eb8550b096_19
                _roots.operands[0].append(value_29)
                return value_29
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e(state, local_t2p_l21450_eebdb1437c_0, local_t2p_l21451_a979181dab_1, local_t2p_l21452_7295f54669_2, local_t2p_l21453_9d483bd0dc_3):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e = True
    with state._heap.frame(state, (local_t2p_l21450_eebdb1437c_0, local_t2p_l21451_a979181dab_1, local_t2p_l21452_7295f54669_2, local_t2p_l21453_9d483bd0dc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21450_eebdb1437c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l21452_7295f54669_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = 0.0
                if math.isnan(value_10):
                    value_10 = 0
                elif math.isinf(value_10):
                    value_10 = ((1 << 64) - 1) if value_10 > 0 else 0
                else:
                    value_10 = int(value_10)
                value_11 = int(value_10) & ((1 << 64) - 1)
                if value_11 < 0 or value_11 >= len(value_9.cells):
                    raise PortableFault(1, None)
                value_12 = value_9.cells[value_11].get()
                _stmt_stack[-1].append(value_12)
                local_t2p_l21454_ad8ecaa628_12 = value_12
                _roots.scopes[-1].append(local_t2p_l21454_ad8ecaa628_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l21451_a979181dab_1.get()
                value_15 = value_14 == "href"
                if value_15:
                    value_17 = local_t2p_l21454_ad8ecaa628_12
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                    value_16 = value_19
                else:
                    value_20 = local_t2p_l21451_a979181dab_1.get()
                    value_21 = value_20 == "origin"
                    if value_21:
                        value_23 = local_t2p_l21454_ad8ecaa628_12
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[11].get() if value_24._addressed & (1 << 11) else value_24._fields[11])
                        value_22 = value_25
                    else:
                        value_26 = local_t2p_l21451_a979181dab_1.get()
                        value_27 = value_26 == "protocol"
                        if value_27:
                            value_29 = local_t2p_l21454_ad8ecaa628_12
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
                            value_28 = value_31
                        else:
                            value_32 = local_t2p_l21451_a979181dab_1.get()
                            value_33 = value_32 == "username"
                            if value_33:
                                value_35 = local_t2p_l21454_ad8ecaa628_12
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
                                value_34 = value_37
                            else:
                                value_38 = local_t2p_l21451_a979181dab_1.get()
                                value_39 = value_38 == "password"
                                if value_39:
                                    value_41 = local_t2p_l21454_ad8ecaa628_12
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = (value_42._fields[7].get() if value_42._addressed & (1 << 7) else value_42._fields[7])
                                    value_40 = value_43
                                else:
                                    value_44 = local_t2p_l21451_a979181dab_1.get()
                                    value_45 = value_44 == "host"
                                    if value_45:
                                        value_47 = local_t2p_l21454_ad8ecaa628_12
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = (value_48._fields[4].get() if value_48._addressed & (1 << 4) else value_48._fields[4])
                                        value_46 = value_49
                                    else:
                                        value_50 = local_t2p_l21451_a979181dab_1.get()
                                        value_51 = value_50 == "hostname"
                                        if value_51:
                                            value_53 = local_t2p_l21454_ad8ecaa628_12
                                            if value_53 is None:
                                                raise PortableFault(1, None)
                                            value_54 = value_53.get()
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
                                            value_52 = value_55
                                        else:
                                            value_56 = local_t2p_l21451_a979181dab_1.get()
                                            value_57 = value_56 == "port"
                                            if value_57:
                                                value_59 = local_t2p_l21454_ad8ecaa628_12
                                                if value_59 is None:
                                                    raise PortableFault(1, None)
                                                value_60 = value_59.get()
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = (value_60._fields[5].get() if value_60._addressed & (1 << 5) else value_60._fields[5])
                                                value_58 = value_61
                                            else:
                                                value_62 = local_t2p_l21451_a979181dab_1.get()
                                                value_63 = value_62 == "pathname"
                                                if value_63:
                                                    value_65 = local_t2p_l21454_ad8ecaa628_12
                                                    if value_65 is None:
                                                        raise PortableFault(1, None)
                                                    value_66 = value_65.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = (value_66._fields[8].get() if value_66._addressed & (1 << 8) else value_66._fields[8])
                                                    value_64 = value_67
                                                else:
                                                    value_68 = local_t2p_l21451_a979181dab_1.get()
                                                    value_69 = value_68 == "search"
                                                    if value_69:
                                                        value_71 = local_t2p_l21454_ad8ecaa628_12
                                                        if value_71 is None:
                                                            raise PortableFault(1, None)
                                                        value_72 = value_71.get()
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = (value_72._fields[9].get() if value_72._addressed & (1 << 9) else value_72._fields[9])
                                                        value_70 = value_73
                                                    else:
                                                        value_74 = local_t2p_l21454_ad8ecaa628_12
                                                        if value_74 is None:
                                                            raise PortableFault(1, None)
                                                        value_75 = value_74.get()
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = (value_75._fields[10].get() if value_75._addressed & (1 << 10) else value_75._fields[10])
                                                        value_70 = value_76
                                                    value_64 = value_70
                                                value_58 = value_64
                                            value_52 = value_58
                                        value_46 = value_52
                                    value_40 = value_46
                                value_34 = value_40
                            value_28 = value_34
                        value_22 = value_28
                    value_16 = value_22
                value_77 = _Cell(value_16)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_77)
                _stmt_stack[-1].append(value_78)
                _roots.operands[0].append(value_78)
                return value_78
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14(state, local_t2p_l21455_6c45413d49_0, local_t2p_l21456_ed0e69b0d2_1, local_t2p_l21457_4af02c7ea0_2, local_t2p_l21458_253f63126f_3):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14, unit_244ecdbd82c0, unit_51fda80c043a, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14:
        from pcc_node_runtime.runtime.units.runtime_source import node_http_location_984addf571 as unit_244ecdbd82c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14 = True
    with state._heap.frame(state, (local_t2p_l21455_6c45413d49_0, local_t2p_l21456_ed0e69b0d2_1, local_t2p_l21457_4af02c7ea0_2, local_t2p_l21458_253f63126f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21455_6c45413d49_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l21457_4af02c7ea0_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l21459_6a5f5eac85_8 = value_8
                _roots.scopes[-1].append(local_t2p_l21459_6a5f5eac85_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l21456_ed0e69b0d2_1.get()
                value_11 = value_10 != "protocol"
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l21456_ed0e69b0d2_1.get()
                        value_13 = "t2p: URL setter not admitted for " + value_12
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_14)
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
                        value_16 = local_t2p_l21458_253f63126f_3.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(0.0)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_20)
                        value_22 = value_21.encode('utf-16-le')
                        def value_23(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_24 = _roots.keep(value_23(value_22))
                        local_t2p_l21460_10d0230f42_24 = _roots.bind(_Cell(value_24))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l21460_10d0230f42_24)
                    value_27 = value_26
                local_t2p_l21461_e0cc410179_27 = value_27
                _roots.scopes[-1].append(local_t2p_l21461_e0cc410179_27)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l21462_f601b4e1f7_28 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_30 = local_t2p_l21462_f601b4e1f7_28
                        value_31 = local_t2p_l21461_e0cc410179_27
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        value_33 = len(value_32.cells)
                        value_34 = int(value_33) & ((1 << 64) - 1)
                        value_35 = float(value_34)
                        value_36 = value_30 < value_35
                        value_37 = value_36
                        if value_36:
                            value_38 = local_t2p_l21461_e0cc410179_27
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_40 = local_t2p_l21462_f601b4e1f7_28
                            value_41 = value_40
                            if math.isnan(value_41):
                                value_41 = 0
                            elif math.isinf(value_41):
                                value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                            else:
                                value_41 = int(value_41)
                            value_42 = int(value_41) & ((1 << 64) - 1)
                            if value_42 < 0 or value_42 >= len(value_39.cells):
                                raise PortableFault(1, None)
                            value_43 = value_39.cells[value_42].get()
                            value_44 = value_43 != 58.0
                            value_37 = value_44
                        value_45 = value_37
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_45:
                        break
                    try:
                        try:
                            value_46 = local_t2p_l21462_f601b4e1f7_28
                            value_47 = value_46 + 1.0
                            local_t2p_l21462_f601b4e1f7_28 = value_47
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
                value_48 = local_t2p_l21459_6a5f5eac85_8
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                value_50 = 0.0
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 64) - 1)
                if value_51 < 0 or value_51 >= len(value_49.cells):
                    raise PortableFault(1, None)
                value_52 = value_49.cells[value_51].get()
                local_t2p_l21463_f4cb828c39_52 = value_52
                _roots.scopes[-1].append(local_t2p_l21463_f4cb828c39_52)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_54 = local_t2p_l21463_f4cb828c39_52
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                        value_57 = value_56.encode('utf-16-le')
                        def value_58(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_59 = value_58(value_57)
                        local_t2p_l21464_42da83383b_59 = _roots.bind(_Cell(value_59))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = _roots.keep(local_t2p_l21464_42da83383b_59)
                    value_62 = value_61
                local_t2p_l21465_5935aa7ac4_62 = value_62
                _roots.scopes[-1].append(local_t2p_l21465_5935aa7ac4_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l21461_e0cc410179_27
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = 0.0
                if math.isnan(value_66):
                    value_66 = 0
                elif math.isinf(value_66):
                    value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                else:
                    value_66 = int(value_66)
                value_67 = int(value_66) & ((1 << 64) - 1)
                value_68 = local_t2p_l21462_f601b4e1f7_28
                value_69 = value_68
                if math.isnan(value_69):
                    value_69 = 0
                elif math.isinf(value_69):
                    value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                else:
                    value_69 = int(value_69)
                value_70 = int(value_69) & ((1 << 64) - 1)
                if value_67 < 0 or value_70 < value_67 or value_70 > len(value_65.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_71 = _roots.keep(bytearray())
                for value_72 in range(value_67, value_70):
                    value_73 = _roots.keep(value_65.cells[value_72].get())
                    if not (0 <= value_73 <= 65535) or int(value_73) != value_73:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_74 = int(value_73)
                    value_71.append(value_74 & 255)
                    value_71.append(value_74 >> 8)
                try:
                    value_75 = value_71.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_76 = local_t2p_l21465_5935aa7ac4_62
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                with _roots.heap.scope_context:
                    try:
                        value_78 = local_t2p_l21463_f4cb828c39_52
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78.get()
                        value_80 = (value_79._fields[2].get() if value_79._addressed & (1 << 2) else value_79._fields[2])
                        value_81 = value_80.encode('utf-16-le')
                        def value_82(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_83 = value_82(value_81)
                        local_t2p_l21466_9849e5340f_83 = _roots.bind(_Cell(value_83))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_85 = _roots.keep(local_t2p_l21466_9849e5340f_83)
                    value_86 = value_85
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86.get()
                _stmt_stack[-1].append(value_87)
                value_88 = len(value_87.cells)
                value_89 = int(value_88) & ((1 << 64) - 1)
                value_90 = float(value_89)
                value_91 = value_90 - 1.0
                value_92 = value_91
                if math.isnan(value_92):
                    value_92 = 0
                elif math.isinf(value_92):
                    value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                else:
                    value_92 = int(value_92)
                value_93 = int(value_92) & ((1 << 64) - 1)
                value_94 = local_t2p_l21465_5935aa7ac4_62
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94.get()
                _stmt_stack[-1].append(value_95)
                value_96 = len(value_95.cells)
                value_97 = int(value_96) & ((1 << 64) - 1)
                value_98 = float(value_97)
                value_99 = value_98
                if math.isnan(value_99):
                    value_99 = 0
                elif math.isinf(value_99):
                    value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                else:
                    value_99 = int(value_99)
                value_100 = int(value_99) & ((1 << 64) - 1)
                if value_93 < 0 or value_100 < value_93 or value_100 > len(value_77.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_101 = _roots.keep(bytearray())
                for value_102 in range(value_93, value_100):
                    value_103 = _roots.keep(value_77.cells[value_102].get())
                    if not (0 <= value_103 <= 65535) or int(value_103) != value_103:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_104 = int(value_103)
                    value_101.append(value_104 & 255)
                    value_101.append(value_104 >> 8)
                try:
                    value_105 = value_101.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_106 = value_75 + value_105
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(True)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_107, value_108)
                _stmt_stack[-1].append(value_109)
                local_t2p_l21467_6c0b66eb07_109 = value_109
                _roots.scopes[-1].append(local_t2p_l21467_6c0b66eb07_109)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_111 = local_t2p_l21467_6c0b66eb07_109
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _stmt_stack[-1].append(value_112)
                value_113 = (value_112._fields[0].get() if value_112._addressed & (1 << 0) else value_112._fields[0])
                value_114 = value_113
                if value_113:
                    value_115 = local_t2p_l21467_6c0b66eb07_109
                    if value_115 is None:
                        raise PortableFault(1, None)
                    value_116 = value_115.get()
                    _stmt_stack[-1].append(value_116)
                    value_117 = (value_116._fields[1].get() if value_116._addressed & (1 << 1) else value_116._fields[1])
                    value_118 = value_117 != ""
                    value_114 = value_118
                if value_114:
                    try:
                        value_119 = None
                        try:
                            value_121 = local_t2p_l21459_6a5f5eac85_8
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_122 = value_121.get()
                            value_120 = value_122
                        except PortableFault as value_123:
                            value_119 = value_123
                            value_120 = None
                        value_124 = 0.0
                        if math.isnan(value_124):
                            value_124 = 0
                        elif math.isinf(value_124):
                            value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                        else:
                            value_124 = int(value_124)
                        value_125 = int(value_124) & ((1 << 64) - 1)
                        value_126 = local_t2p_l21467_6c0b66eb07_109
                        if value_119 is not None:
                            raise value_119
                        if value_125 < 0 or value_125 >= len(value_120.cells):
                            raise PortableFault(1, None)
                        value_120.cells[value_125].value = value_126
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
                value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f(state, local_t2p_l21468_6efd74bb3f_0, local_t2p_l21469_5df1d26130_1, local_t2p_l21470_76f821a86e_2):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f = True
    with state._heap.frame(state, (local_t2p_l21468_6efd74bb3f_0, local_t2p_l21469_5df1d26130_1, local_t2p_l21470_76f821a86e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21468_6efd74bb3f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l21469_5df1d26130_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = 0.0
                if math.isnan(value_9):
                    value_9 = 0
                elif math.isinf(value_9):
                    value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
                else:
                    value_9 = int(value_9)
                value_10 = int(value_9) & ((1 << 64) - 1)
                if value_10 < 0 or value_10 >= len(value_8.cells):
                    raise PortableFault(1, None)
                value_11 = value_8.cells[value_10].get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_14)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4(state, local_t2p_l21471_232f77a2d1_0, local_t2p_l21472_07300f5dc7_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4 = True
    with state._heap.frame(state, (local_t2p_l21471_232f77a2d1_0, local_t2p_l21472_07300f5dc7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l21473_fc0e546076_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l21473_fc0e546076_3)
                    value_6 = value_5
                local_t2p_l21474_6ddc36c949_6 = value_6
                _roots.scopes[-1].append(local_t2p_l21474_6ddc36c949_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l21472_07300f5dc7_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l21471_232f77a2d1_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l21472_07300f5dc7_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l21474_6ddc36c949_6
                    if not isinstance(value_12, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
                    value_16 = _roots.keep(value_12.entries.get(id(value_14)))
                    if value_16 is None:
                        value_17 = value_15
                    else:
                        value_17 = value_16[1]
                    value_18 = _roots.keep(value_17)
                    value_11 = value_18
                else:
                    value_19 = local_t2p_l21474_6ddc36c949_6
                    value_11 = value_19
                local_t2p_l21475_c689775d51_19 = value_11
                _roots.scopes[-1].append(local_t2p_l21475_c689775d51_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l21475_c689775d51_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = len(value_22.cells)
                value_24 = int(value_23) & ((1 << 64) - 1)
                value_25 = float(value_24)
                value_26 = value_25 == 0.0
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27)
                        _stmt_stack[-1].append(value_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l21475_c689775d51_19
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                value_31 = 0.0
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_33 = value_30.cells[value_32].get()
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05(state, local_t2p_l21476_8428f1dcac_0, local_t2p_l21477_176fa06b9c_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05 = True
    with state._heap.frame(state, (local_t2p_l21476_8428f1dcac_0, local_t2p_l21477_176fa06b9c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'WebSocket': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9(state, local_t2p_l21478_100120c224_0, local_t2p_l21479_bbf57351b1_1, local_t2p_l21480_cdb58f266e_2, local_t2p_l21481_5acce61615_3, local_t2p_l21482_5c9b1354bc_4, local_t2p_l21483_ab0faa21bb_5):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9, unit_244ecdbd82c0, unit_51fda80c043a, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9:
        from pcc_node_runtime.runtime.units.runtime_source import node_http_location_984addf571 as unit_244ecdbd82c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9 = True
    with state._heap.frame(state, (local_t2p_l21478_100120c224_0, local_t2p_l21479_bbf57351b1_1, local_t2p_l21480_cdb58f266e_2, local_t2p_l21481_5acce61615_3, local_t2p_l21482_5c9b1354bc_4, local_t2p_l21483_ab0faa21bb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l21482_5c9b1354bc_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: missing WebSocket receiver")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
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
                value_12 = local_t2p_l21483_ab0faa21bb_5.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 != 1.0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: WebSocket requires the selected single URL argument")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_18)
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
                value_20 = local_t2p_l21483_ab0faa21bb_5.get()
                _stmt_stack[-1].append(value_20)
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
                if value_23 < 0 or value_23 >= len(value_21.cells):
                    raise PortableFault(1, None)
                value_24 = value_21.cells[value_23].get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_26)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l21484_be6349dc97_30 = value_30
                _roots.scopes[-1].append(local_t2p_l21484_be6349dc97_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l21484_be6349dc97_30
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                value_35 = value_34 != "wss:"
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l21484_be6349dc97_30
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                    value_40 = value_39 != "workspace.invalid"
                    value_36 = value_40
                value_41 = value_36
                if not value_36:
                    value_42 = local_t2p_l21484_be6349dc97_30
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = (value_43._fields[5].get() if value_43._addressed & (1 << 5) else value_43._fields[5])
                    value_45 = value_44 != ""
                    value_41 = value_45
                value_46 = value_41
                if not value_41:
                    value_47 = local_t2p_l21484_be6349dc97_30
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = (value_48._fields[10].get() if value_48._addressed & (1 << 10) else value_48._fields[10])
                    value_50 = value_49 != ""
                    value_46 = value_50
                value_51 = value_46
                if not value_46:
                    value_52 = local_t2p_l21484_be6349dc97_30
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52.get()
                    _stmt_stack[-1].append(value_53)
                    value_54 = (value_53._fields[6].get() if value_53._addressed & (1 << 6) else value_53._fields[6])
                    value_55 = value_54 != ""
                    value_51 = value_55
                value_56 = value_51
                if not value_51:
                    value_57 = local_t2p_l21484_be6349dc97_30
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = (value_58._fields[7].get() if value_58._addressed & (1 << 7) else value_58._fields[7])
                    value_60 = value_59 != ""
                    value_56 = value_60
                if value_56:
                    _stmt_stack.append([])
                    try:
                        value_61 = _Cell("t2p: WebSocket outside the offline document policy needs a real transport")
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_61)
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
                value_63 = local_t2p_l21484_be6349dc97_30
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _stmt_stack[-1].append(value_64)
                value_65 = (value_64._fields[9].get() if value_64._addressed & (1 << 9) else value_64._fields[9])
                value_66 = value_65 != ""
                if value_66:
                    _stmt_stack.append([])
                    try:
                        value_67 = _Cell("t2p: selected desktop stream requires a plain path")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_67)
                        _stmt_stack[-1].append(value_68)
                        _roots.operands[0].append(value_68)
                        return value_68
                    except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l21480_cdb58f266e_2.get()
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l21480_cdb58f266e_2.get()
                _stmt_stack[-1].append(value_70)
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                value_72 = value_71 + 1.0
                if value_69 is None:
                    raise PortableFault(1, None)
                value_69.value = value_72
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_73 = local_t2p_l21482_5c9b1354bc_4.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _storage._copy_722c8d56560652(value_73, False)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l21480_cdb58f266e_2.get()
                        _stmt_stack[-1].append(value_75)
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        value_77 = local_t2p_l21484_be6349dc97_30
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = (value_78._fields[8].get() if value_78._addressed & (1 << 8) else value_78._fields[8])
                        value_80 = local_t2p_l21484_be6349dc97_30
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = (value_81._fields[11].get() if value_81._addressed & (1 << 11) else value_81._fields[11])
                        value_83 = _roots.keep(Type_t2p_rt_browser_program_ts_DocumentSocket_4872ba8f11(value_74, 0.0, value_76, value_79, value_82, False))
                        local_t2p_l21485_8b52db64c6_83 = _roots.bind(_Cell(value_83))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_85 = _roots.keep(local_t2p_l21485_8b52db64c6_83)
                    value_86 = value_85
                local_t2p_l21486_b74326fc0c_86 = value_86
                _roots.scopes[-1].append(local_t2p_l21486_b74326fc0c_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_88 = local_t2p_l21486_b74326fc0c_86
                        value_89 = _Cell(value_88)
                        value_90 = _Vector([value_89], 1)
                        local_t2p_l21487_c3d46f7bd0_90 = _roots.bind(_Cell(value_90))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = _roots.keep(local_t2p_l21487_c3d46f7bd0_90)
                    value_93 = value_92
                local_t2p_l21488_f3487550fb_93 = value_93
                _roots.scopes[-1].append(local_t2p_l21488_f3487550fb_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l21481_5acce61615_3.get()
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l21482_5c9b1354bc_4.get()
                _stmt_stack[-1].append(value_96)
                if value_96.tag != 7:
                    raise PortableFault(1, None)
                value_97 = value_96._read(0)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l21488_f3487550fb_93
                if not isinstance(value_95, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_95.check(state._heap, value_97, 1, "t2p: invalid weak-table handle")
                value_95.set_entry(value_97, value_98)
            except (_Return, _Thrown) as _stmt_error:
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
                value_99 = None
                try:
                    value_101 = local_t2p_l21482_5c9b1354bc_4.get()
                    if value_101.tag != 7:
                        raise PortableFault(1, None)
                    value_102 = value_101._read(0)
                    if value_102 is None:
                        raise PortableFault(1, None)
                    value_103 = value_102.get()
                    value_100 = value_103
                except PortableFault as value_104:
                    value_99 = value_104
                    value_100 = None
                if value_99 is not None:
                    raise value_99
                value_100._cell(10).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_105 = local_t2p_l21482_5c9b1354bc_4.get()
                _stmt_stack[-1].append(value_105)
                if value_105.tag != 7:
                    raise PortableFault(1, None)
                value_106 = value_105._read(0)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("url")
                _stmt_stack[-1].append(value_108)
                value_109 = local_t2p_l21484_be6349dc97_30
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109.get()
                _stmt_stack[-1].append(value_110)
                value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(True)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(False)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(False)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_107, value_108, value_114, value_115, value_116, value_117)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = local_t2p_l21478_100120c224_0.get()
                _stmt_stack[-1].append(value_119)
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                _stmt_stack[-1].append(value_120)
                value_121 = (value_120._fields[3].get() if value_120._addressed & (1 << 3) else value_120._fields[3])
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l21482_5c9b1354bc_4.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _storage._copy_722c8d56560652(value_123, False)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_122, value_125)
                _stmt_stack[-1].append(value_126)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_127 = local_t2p_l21479_bbf57351b1_1.get()
                _stmt_stack[-1].append(value_127)
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127.get()
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l21486_b74326fc0c_86
                value_130 = value_128.capacity
                try:
                    value_128.cells.append(_Cell(value_129))
                    value_131 = len(value_128.cells)
                    value_128.capacity = value_130 if value_131 <= value_130 else max(value_131, max(1, value_130 * 2))
                    if value_128.capacity != value_130:
                        value_128.owner = object()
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
                value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e(state, local_t2p_l21489_d2d291cd91_0, local_t2p_l21490_a0aecc7013_1, local_t2p_l21491_b779153c0b_2):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e = True
    with state._heap.frame(state, (local_t2p_l21489_d2d291cd91_0, local_t2p_l21490_a0aecc7013_1, local_t2p_l21491_b779153c0b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21489_d2d291cd91_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l21490_a0aecc7013_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_10)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2(state, local_t2p_l21492_90e367a703_0, local_t2p_l21493_e3a0f02372_1, local_t2p_l21494_54b74355c1_2, local_t2p_l21495_bffdeda3ed_3, local_t2p_l21496_3e920af8c3_4):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2 = True
    with state._heap.frame(state, (local_t2p_l21492_90e367a703_0, local_t2p_l21493_e3a0f02372_1, local_t2p_l21494_54b74355c1_2, local_t2p_l21495_bffdeda3ed_3, local_t2p_l21496_3e920af8c3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l21494_54b74355c1_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l21495_bffdeda3ed_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l21497_162d2535bb_9 = value_9
                _roots.scopes[-1].append(local_t2p_l21497_162d2535bb_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l21497_162d2535bb_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = value_13 == 0.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l21492_90e367a703_0.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("InvalidStateError")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("WebSocket is still connecting.")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_18, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        raise _Thrown("_exception_722c8d56560652", value_21, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l21497_162d2535bb_9
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                value_25 = value_24 != 1.0
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                value_27 = local_t2p_l21496_3e920af8c3_4.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(0.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l21498_fcbcd83714_30 = value_30
                _roots.scopes[-1].append(local_t2p_l21498_fcbcd83714_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l21498_fcbcd83714_30
                value_33 = _storage._read_tag_722c8d56560652(value_32, _roots.operands[-1])
                value_34 = value_33 != 4
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = _Cell("t2p: desktop socket requires a text message")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_35)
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
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l21493_e3a0f02372_1.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = 0.0
                if math.isnan(value_39):
                    value_39 = 0
                elif math.isinf(value_39):
                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                else:
                    value_39 = int(value_39)
                value_40 = int(value_39) & ((1 << 64) - 1)
                if value_40 < 0 or value_40 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_41 = value_38.cells[value_40].get()
                _stmt_stack[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l21497_162d2535bb_9
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                value_47 = local_t2p_l21498_fcbcd83714_30
                if value_47.tag != 4:
                    raise PortableFault(1, None)
                value_48 = value_47._read(0)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_49 = value_43.invoke(3.0, value_46, "", value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l21499_b598dbc264_49 = value_49
                _roots.scopes[-1].append(local_t2p_l21499_b598dbc264_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l21499_b598dbc264_49
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _stmt_stack[-1].append(value_52)
                value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                value_54 = value_53 != 1.0
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = _Cell("t2p: desktop socket send failed")
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_55)
                        _stmt_stack[-1].append(value_56)
                        raise _Return(value_56)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_57)
                raise _Return(value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e(state, local_t2p_l21500_704367a299_0, local_t2p_l21501_8653f37fb9_1, local_t2p_l21502_2519e378b7_2):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e = True
    with state._heap.frame(state, (local_t2p_l21500_704367a299_0, local_t2p_l21501_8653f37fb9_1, local_t2p_l21502_2519e378b7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21500_704367a299_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l21501_8653f37fb9_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l21503_c9da44b113_7 = value_7
                _roots.scopes[-1].append(local_t2p_l21503_c9da44b113_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l21502_2519e378b7_2.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_13 != 0.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: WebSocket close code and reason need validation")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_15)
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
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l21503_c9da44b113_7
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                value_20 = value_19 < 2.0
                if value_20:
                    try:
                        value_21 = None
                        try:
                            value_23 = local_t2p_l21503_c9da44b113_7
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_22 = value_24
                        except PortableFault as value_25:
                            value_21 = value_25
                            value_22 = None
                        if value_21 is not None:
                            raise value_21
                        value_22._cell(1).value = 2.0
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
                value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_26)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c(state, local_t2p_l21504_dad3815179_0, local_t2p_l21505_3a544c3118_1, local_t2p_l21506_250e758ec8_2, local_t2p_l21507_073a5b6c26_3, local_t2p_l21508_61c0b474d5_4):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c = True
    with state._heap.frame(state, (local_t2p_l21504_dad3815179_0, local_t2p_l21505_3a544c3118_1, local_t2p_l21506_250e758ec8_2, local_t2p_l21507_073a5b6c26_3, local_t2p_l21508_61c0b474d5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l21504_dad3815179_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l21508_61c0b474d5_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_12)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l21508_61c0b474d5_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13(state, value_7, value_14, value_19)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75(state, local_t2p_l21509_0d6a08cd68_0, local_t2p_l21510_676a3e82c4_1, local_t2p_l21511_9bd8ac7a27_2, local_t2p_l21512_4f4e61c6e7_3, local_t2p_l21513_017786e396_4):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75, unit_6ae9d39a37b1, unit_a3f5c78ce292, unit_b33da46ed721, unit_c5fed1039dd5, unit_de618a50001c, unit_e90ebee151f7, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75 = True
    with state._heap.frame(state, (local_t2p_l21509_0d6a08cd68_0, local_t2p_l21510_676a3e82c4_1, local_t2p_l21511_9bd8ac7a27_2, local_t2p_l21512_4f4e61c6e7_3, local_t2p_l21513_017786e396_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l21511_9bd8ac7a27_2.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = value_7 == "message"
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l21513_017786e396_4.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l21509_0d6a08cd68_0.get()
                        _stmt_stack[-1].append(value_11)
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l21512_4f4e61c6e7_3.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l21510_676a3e82c4_1.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[4].get() if value_21._addressed & (1 << 4) else value_21._fields[4])
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55(state, value_14, value_19, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_10, value_25)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_27 = local_t2p_l21511_9bd8ac7a27_2.get()
                        _stmt_stack[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = value_28 == "open"
                        if value_29:
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l21513_017786e396_4.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l21509_0d6a08cd68_0.get()
                                _stmt_stack[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell("Event")
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell("open")
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(False)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(False)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(False)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(True)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_35, value_36, value_37, value_38, value_39, value_40, value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_31, value_43)
                            except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l21511_9bd8ac7a27_2.get()
                                    _stmt_stack[-1].append(value_45)
                                    if value_45 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.get()
                                    value_47 = value_46 == "error"
                                    if value_47:
                                        def value_48():
                                            with _roots.heap.statement_context:
                                                value_49 = local_t2p_l21513_017786e396_4.get()
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = local_t2p_l21509_0d6a08cd68_0.get()
                                                _stmt_stack[-1].append(value_51)
                                                if value_51 is None:
                                                    raise PortableFault(1, None)
                                                value_52 = value_51.get()
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = (value_52._fields[3].get() if value_52._addressed & (1 << 3) else value_52._fields[3])
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = _Cell(value_53)
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _Cell("Event")
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = _Cell("error")
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = _Cell(False)
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell(False)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = _Cell(False)
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = _Cell(True)
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_54, value_55, value_56, value_57, value_58, value_59, value_60)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _Cell(value_61)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_50, value_62)
                                        value_48()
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
                                    value_64 = local_t2p_l21509_0d6a08cd68_0.get()
                                    _stmt_stack[-1].append(value_64)
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = (value_65._fields[13].get() if value_65._addressed & (1 << 13) else value_65._fields[13])
                                    _stmt_stack[-1].append(value_66)
                                    if value_66 is None:
                                        raise PortableFault(1, None)
                                    value_67 = value_66.get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = (value_67._fields[7].get() if value_67._addressed & (1 << 7) else value_67._fields[7])
                                    if value_68:
                                        def value_69():
                                            with _roots.heap.statement_context:
                                                value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                _stmt_stack[-1].append(value_70)
                                                _roots.operands[0].append(value_70)
                                                return (value_70,)
                                        _forwarded = value_69()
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
                                _stmt_stack.append([])
                                try:
                                    value_71 = local_t2p_l21509_0d6a08cd68_0.get()
                                    _stmt_stack[-1].append(value_71)
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = (value_72._fields[3].get() if value_72._addressed & (1 << 3) else value_72._fields[3])
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell("Event")
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell("close")
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(False)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(False)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(False)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(True)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_74, value_75, value_76, value_77, value_78, value_79, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    local_t2p_l21514_315de74efe_81 = _roots.bind(_Cell(value_81))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l21514_315de74efe_81.get()
                                    _stmt_stack[-1].append(value_83)
                                    if value_83 is None:
                                        raise PortableFault(1, None)
                                    value_84 = value_83.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = (value_84._fields[3].get() if value_84._addressed & (1 << 3) else value_84._fields[3])
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _storage._read_tag_722c8d56560652(value_85, _roots.operands[-1])
                                    value_87 = value_86 == 7
                                    if value_87:
                                        def value_88():
                                            with _roots.heap.statement_context:
                                                value_89 = local_t2p_l21514_315de74efe_81.get()
                                                _stmt_stack[-1].append(value_89)
                                                if value_89 is None:
                                                    raise PortableFault(1, None)
                                                value_90 = value_89.get()
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
                                                _stmt_stack[-1].append(value_91)
                                                if value_91.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_92 = value_91._read(0)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = _Cell(value_92)
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = _Cell("code")
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = local_t2p_l21511_9bd8ac7a27_2.get()
                                                _stmt_stack[-1].append(value_95)
                                                if value_95 is None:
                                                    raise PortableFault(1, None)
                                                value_96 = value_95.get()
                                                value_97 = value_96 == "close"
                                                if value_97:
                                                    value_98 = 1000.0
                                                else:
                                                    value_98 = 1006.0
                                                value_99 = _Cell(value_98)
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = _Cell(value_100)
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell(True)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = _Cell(False)
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = _Cell(False)
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_93, value_94, value_101, value_102, value_103, value_104)
                                            with _roots.heap.statement_context:
                                                value_106 = local_t2p_l21514_315de74efe_81.get()
                                                _stmt_stack[-1].append(value_106)
                                                if value_106 is None:
                                                    raise PortableFault(1, None)
                                                value_107 = value_106.get()
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = (value_107._fields[3].get() if value_107._addressed & (1 << 3) else value_107._fields[3])
                                                _stmt_stack[-1].append(value_108)
                                                if value_108.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_109 = value_108._read(0)
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = _Cell(value_109)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = _Cell("reason")
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = _Cell("")
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_112)
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = _Cell(value_113)
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = _Cell(True)
                                                _stmt_stack[-1].append(value_115)
                                                value_116 = _Cell(False)
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = _Cell(False)
                                                _stmt_stack[-1].append(value_117)
                                                value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_110, value_111, value_114, value_115, value_116, value_117)
                                            with _roots.heap.statement_context:
                                                value_119 = local_t2p_l21514_315de74efe_81.get()
                                                _stmt_stack[-1].append(value_119)
                                                if value_119 is None:
                                                    raise PortableFault(1, None)
                                                value_120 = value_119.get()
                                                _stmt_stack[-1].append(value_120)
                                                value_121 = (value_120._fields[3].get() if value_120._addressed & (1 << 3) else value_120._fields[3])
                                                _stmt_stack[-1].append(value_121)
                                                if value_121.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_122 = value_121._read(0)
                                                _stmt_stack[-1].append(value_122)
                                                value_123 = _Cell(value_122)
                                                _stmt_stack[-1].append(value_123)
                                                value_124 = _Cell("wasClean")
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = local_t2p_l21511_9bd8ac7a27_2.get()
                                                _stmt_stack[-1].append(value_125)
                                                if value_125 is None:
                                                    raise PortableFault(1, None)
                                                value_126 = value_125.get()
                                                value_127 = value_126 == "close"
                                                value_128 = _Cell(value_127)
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_128)
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = _Cell(value_129)
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = _Cell(True)
                                                _stmt_stack[-1].append(value_131)
                                                value_132 = _Cell(False)
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = _Cell(False)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_123, value_124, value_130, value_131, value_132, value_133)
                                        value_88()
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
                                    value_135 = local_t2p_l21513_017786e396_4.get()
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = local_t2p_l21514_315de74efe_81.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_136, value_138)
                                except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_140)
                _roots.operands[0].append(value_140)
                return value_140
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d(state, local_t2p_l21515_9730631c82_0, local_t2p_l21516_642a32b366_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_b6ca6f9f2f50, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_node_runtime.runtime.units.runtime_source.node_fetch_24d56abf56.functions import part_5 as unit_b6ca6f9f2f50
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d = True
    with state._heap.frame(state, (local_t2p_l21515_9730631c82_0, local_t2p_l21516_642a32b366_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21516_642a32b366_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 == 7
                value_8 = value_7
                if value_7:
                    value_9 = local_t2p_l21516_642a32b366_1.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell("aborted")
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16)
                    value_8 = value_17
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l21516_642a32b366_1.get()
                        _stmt_stack[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[2].get() if value_21._addressed & (1 << 2) else value_21._fields[2])
                        _stmt_stack[-1].append(value_22)
                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l21516_642a32b366_1.get()
                                _stmt_stack[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                                _stmt_stack[-1].append(value_29)
                                value_30 = _storage._copy_722c8d56560652(value_29, False)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell("reason")
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _roots.keep(_Vector([value_34], 1))
                                local_t2p_l21517_3d54c2d372_35 = _roots.bind(_Cell(value_35))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = _roots.keep(local_t2p_l21517_3d54c2d372_35)
                            value_38 = value_37
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_24, value_26, value_39)
                        _stmt_stack[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                    except (_Return, _Thrown) as _stmt_error:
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
                value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_41)
                local_t2p_l21518_054f38a899_41 = value_41
                _roots.scopes[-1].append(local_t2p_l21518_054f38a899_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l21515_9730631c82_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = fn_t2p_rt_browser_program_ts_transports_175_7518afdddd(state, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l21519_58886b3b0d_45 = value_45
                _roots.scopes[-1].append(local_t2p_l21519_58886b3b0d_45)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l21520_69ee3bc225_46 = 404.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_48)
                local_t2p_l21521_1d3bf315d7_48 = _roots.bind(_Cell(value_48))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l21519_58886b3b0d_45
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = len(value_51.cells)
                value_53 = int(value_52) & ((1 << 64) - 1)
                value_54 = float(value_53)
                value_55 = value_54 != 0.0
                if value_55:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_56 = local_t2p_l21519_58886b3b0d_45
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = 0.0
                            if math.isnan(value_58):
                                value_58 = 0
                            elif math.isinf(value_58):
                                value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                            else:
                                value_58 = int(value_58)
                            value_59 = int(value_58) & ((1 << 64) - 1)
                            if value_59 < 0 or value_59 >= len(value_57.cells):
                                raise PortableFault(1, None)
                            value_60 = value_57.cells[value_59].get()
                            _stmt_stack[-1].append(value_60)
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l21516_642a32b366_1.get()
                            _stmt_stack[-1].append(value_63)
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = (value_64._fields[2].get() if value_64._addressed & (1 << 2) else value_64._fields[2])
                            value_66 = local_t2p_l21516_642a32b366_1.get()
                            _stmt_stack[-1].append(value_66)
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = (value_67._fields[3].get() if value_67._addressed & (1 << 3) else value_67._fields[3])
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_69 = value_62.invoke(1.0, 0.0, value_65, value_68)
                            _stmt_stack[-1].append(value_69)
                            local_t2p_l21522_6468d05427_69 = value_69
                            _roots.scopes[-1].append(local_t2p_l21522_6468d05427_69)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l21522_6468d05427_69
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                            value_74 = value_73 < 200.0
                            value_75 = value_74
                            if not value_74:
                                value_76 = local_t2p_l21522_6468d05427_69
                                if value_76 is None:
                                    raise PortableFault(1, None)
                                value_77 = value_76.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                                value_79 = value_78 > 599.0
                                value_75 = value_79
                            if value_75:
                                _stmt_stack.append([])
                                try:
                                    value_80 = _Cell("t2p: desktop HTTP status required")
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    _roots.operands[0].append(value_81)
                                    return value_81
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_82 = local_t2p_l21522_6468d05427_69
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                            local_t2p_l21520_69ee3bc225_46 = value_84
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_85 = local_t2p_l21520_69ee3bc225_46
                            value_86 = value_85 != 204.0
                            value_87 = value_86
                            if value_86:
                                value_88 = local_t2p_l21520_69ee3bc225_46
                                value_89 = value_88 != 205.0
                                value_87 = value_89
                            value_90 = value_87
                            if value_87:
                                value_91 = local_t2p_l21520_69ee3bc225_46
                                value_92 = value_91 != 304.0
                                value_90 = value_92
                            if value_90:
                                _stmt_stack.append([])
                                try:
                                    value_93 = local_t2p_l21522_6468d05427_69
                                    if value_93 is None:
                                        raise PortableFault(1, None)
                                    value_94 = value_93.get()
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    local_t2p_l21521_1d3bf315d7_48.value = _storage._store_722c8d56560652(local_t2p_l21521_1d3bf315d7_48.value, value_97)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_98 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                            _stmt_stack[-1].append(value_98)
                            local_t2p_l21523_464a623370_98 = value_98
                            _roots.scopes[-1].append(local_t2p_l21523_464a623370_98)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_100 = local_t2p_l21523_464a623370_98
                            value_101 = _storage._copy_722c8d56560652(value_100, False)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell("content-type")
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell("application/json")
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_102, value_103, value_106)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_108 = local_t2p_l21518_054f38a899_41
                            value_109 = _storage._copy_722c8d56560652(value_108, False)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell("headers")
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l21523_464a623370_98
                            value_113 = _storage._copy_722c8d56560652(value_112, False)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_110, value_111, value_114)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l21518_054f38a899_41
                value_117 = _storage._copy_722c8d56560652(value_116, False)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("status")
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l21520_69ee3bc225_46
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_118, value_119, value_123)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_125 = _Cell("Response")
                _stmt_stack[-1].append(value_125)
                value_126 = unit_b6ca6f9f2f50.fn_t2p_rt_node_fetch_ts_jsNodeFetchBinding__0234065633(state, value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                with _roots.heap.scope_context:
                    try:
                        value_128 = local_t2p_l21521_1d3bf315d7_48.get()
                        value_129 = _storage._copy_722c8d56560652(value_128, False)
                        value_130 = _Cell(value_129)
                        value_131 = local_t2p_l21518_054f38a899_41
                        value_132 = _storage._copy_722c8d56560652(value_131, False)
                        value_133 = _Cell(value_132)
                        value_134 = _Vector([value_130, value_133], 2)
                        local_t2p_l21524_5d483b2d1d_134 = _roots.bind(_Cell(value_134))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_136 = _roots.keep(local_t2p_l21524_5d483b2d1d_134)
                    value_137 = value_136
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_127, value_138)
                _stmt_stack[-1].append(value_139)
                local_t2p_l21525_a6ea93886a_139 = value_139
                _roots.scopes[-1].append(local_t2p_l21525_a6ea93886a_139)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_141 = local_t2p_l21516_642a32b366_1.get()
                _stmt_stack[-1].append(value_141)
                if value_141 is None:
                    raise PortableFault(1, None)
                value_142 = value_141.get()
                _stmt_stack[-1].append(value_142)
                value_143 = (value_142._fields[0].get() if value_142._addressed & (1 << 0) else value_142._fields[0])
                _stmt_stack[-1].append(value_143)
                if value_143 is None:
                    raise PortableFault(1, None)
                value_144 = value_143.get()
                _stmt_stack[-1].append(value_144)
                value_145 = (value_144._fields[1].get() if value_144._addressed & (1 << 1) else value_144._fields[1])
                _stmt_stack[-1].append(value_145)
                value_146 = _storage._copy_722c8d56560652(value_145, False)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                with _roots.heap.scope_context:
                    try:
                        value_150 = local_t2p_l21525_a6ea93886a_139
                        value_151 = _storage._copy_722c8d56560652(value_150, False)
                        value_152 = _Cell(value_151)
                        value_153 = _Vector([value_152], 1)
                        local_t2p_l21526_1f4ebe0e16_153 = _roots.bind(_Cell(value_153))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_155 = _roots.keep(local_t2p_l21526_1f4ebe0e16_153)
                    value_156 = value_155
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_147, value_149, value_157)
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

def fn_t2p_rt_browser_program_ts_authorSheets_3_15cfa32e88(state):
    "Generated function: fn_t2p_rt_browser_program_ts_authorSheets_3_15cfa32e88"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

def fn_t2p_rt_browser_program_ts_indexScripts_4_b3b854a25b(state):
    "Generated function: fn_t2p_rt_browser_program_ts_indexScripts_4_b3b854a25b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

def fn_t2p_rt_browser_program_ts_scriptResource_60c9b931e9(state):
    "Generated function: fn_t2p_rt_browser_program_ts_scriptResource_60c9b931e9"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

def fn_t2p_rt_browser_program_ts_channels_17458_363357a90e(state):
    "Generated function: fn_t2p_rt_browser_program_ts_channels_17458_363357a90e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

def fn_t2p_rt_browser_program_ts_documentSocket_908dd102fa(state):
    "Generated function: fn_t2p_rt_browser_program_ts_documentSocket_908dd102fa"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

def fn_t2p_rt_browser_program_ts_documentReques_a04352f922(state):
    "Generated function: fn_t2p_rt_browser_program_ts_documentReques_a04352f922"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

def fn_t2p_rt_browser_program_ts_t2p_u7432705f7_7b6260de30(state):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_u7432705f7_7b6260de30"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_program_ts_authorSheets_3_15cfa32e88(state)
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

def fn_t2p_rt_browser_program_ts_t2p_u7432705f7_fa4be475e4(state):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_u7432705f7_fa4be475e4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_program_ts_indexScripts_4_b3b854a25b(state)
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

def fn_t2p_rt_browser_program_ts_t2p_u7432705f7_1593164636(state):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_u7432705f7_1593164636"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_program_ts_scriptResource_60c9b931e9(state)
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

def fn_t2p_rt_browser_program_ts_t2p_u7432705f7_4c162e1309(state):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_u7432705f7_4c162e1309"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_program_ts_channels_17458_363357a90e(state)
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

def fn_t2p_rt_browser_program_ts_t2p_u7432705f7_4ac5ba2071(state):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_u7432705f7_4ac5ba2071"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_program_ts_documentSocket_908dd102fa(state)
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

def fn_t2p_rt_browser_program_ts_t2p_u7432705f7_701adba680(state):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_u7432705f7_701adba680"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_program_ts_documentReques_a04352f922(state)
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
