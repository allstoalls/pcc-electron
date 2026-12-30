# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_browser_program_ts_ScriptResource_2f64c21115(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726f6772616d5f7473_s5363726970745265736f757263655f34383735"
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

class Type_t2p_rt_browser_program_ts_JsBrowserProgr_5900e92fa8(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726f6772616d5f7473_s4a7342726f7773657250726f6772616d5f37363036"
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

class Type_t2p_rt_browser_program_ts_JsDesktopReply_32cbdbe1db(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726f6772616d5f7473_s4a734465736b746f705265706c795f3137323033"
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

class Type_t2p_rt_browser_program_ts_DocumentTransp_89263cce5e(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726f6772616d5f7473_s446f63756d656e745472616e73706f72745f3137323534"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_exchange_ab27b729d9(self):
        return self._cell(0)

class Type_t2p_rt_browser_program_ts_DocumentSocket_559415a050(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726f6772616d5f7473_s446f63756d656e74536f636b65745f3138313036"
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

class Type_t2p_rt_browser_program_ts_DocumentReques_720aac9970(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726f6772616d5f7473_s446f63756d656e74526571756573745f3234373732"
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

def fn_t2p_rt_browser_program_ts_jsBrowserAddAu_49cb7f0ab9(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserAddAu_49cb7f0ab9"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l2_2f5406a576_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2_2f5406a576_3)
                    value_6 = value_5
                local_t2p_l3_4724bf89c3_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = state.global_t2p_rt_browser_program_ts_authorSheets_3_b78ff8f416.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3_4724bf89c3_6
                if not isinstance(value_8, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_8.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                value_11 = _roots.keep(value_8.entries.get(id(value_9)))
                if value_11 is None:
                    value_12 = value_10
                else:
                    value_12 = value_11[1]
                value_13 = _roots.keep(value_12)
                local_t2p_l4_683efe3e44_13 = value_13
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l4_683efe3e44_13
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1_135d58562b_1.get()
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
                value_20 = state.global_t2p_rt_browser_program_ts_authorSheets_3_b78ff8f416.get()
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4_683efe3e44_13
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

_linked_fn_t2p_rt_browser_program_ts_attachSheets_3_8d6a26806d = False
def fn_t2p_rt_browser_program_ts_attachSheets_3_8d6a26806d(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_attachSheets_3_8d6a26806d"
    global _linked_fn_t2p_rt_browser_program_ts_attachSheets_3_8d6a26806d, unit_0e067794d24b, unit_683cb9785c52, unit_79b938eedb28, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_program_ts_attachSheets_3_8d6a26806d:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import browser_animation_css_045e3ced04 as unit_683cb9785c52
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_program_ts_attachSheets_3_8d6a26806d = True
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l8_73d7c64049_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l8_73d7c64049_4)
                    value_7 = value_6
                local_t2p_l9_48b1474cb7_7 = value_7
                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = state.global_t2p_rt_browser_program_ts_authorSheets_3_b78ff8f416.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6_67104717c4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9_48b1474cb7_7
                if not isinstance(value_9, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_9.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
                value_12 = _roots.keep(value_9.entries.get(id(value_10)))
                if value_12 is None:
                    value_13 = value_11
                else:
                    value_13 = value_12[1]
                value_14 = _roots.keep(value_13)
                local_t2p_l10_bfb1783f2d_14 = value_14
                _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l10_bfb1783f2d_14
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
                value_22 = local_t2p_l5_b0cb50bf84_0.get()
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
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_30)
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
                        local_t2p_l11_3de17e38ad_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l11_3de17e38ad_32)
                    value_35 = value_34
                local_t2p_l12_ce5cecb714_35 = value_35
                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l13_7c5e0b83ce_36 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_38 = local_t2p_l13_7c5e0b83ce_36
                            value_39 = local_t2p_l10_bfb1783f2d_14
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
                                value_46 = local_t2p_l12_ce5cecb714_35
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l10_bfb1783f2d_14
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l13_7c5e0b83ce_36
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
                                value_60 = local_t2p_l13_7c5e0b83ce_36
                                value_61 = value_60 + 1.0
                                local_t2p_l13_7c5e0b83ce_36 = value_61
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
                        value_62 = local_t2p_l10_bfb1783f2d_14
                        value_63 = local_t2p_l12_ce5cecb714_35
                        value_64 = unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssCatalog_360____efa6143935(value_62, value_63)
                        local_t2p_l14_1e0578a88a_64 = _roots.bind(_Cell(value_64))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = _roots.keep(local_t2p_l14_1e0578a88a_64)
                    value_67 = value_66
                local_t2p_l15_c11a0aeb31_67 = value_67
                _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l5_b0cb50bf84_0.get()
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
                value_73 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = (value_74._fields[11].get() if value_74._addressed & (1 << 11) else value_74._fields[11])
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l15_c11a0aeb31_67
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                with _roots.heap.scope_context:
                    try:
                        value_79 = local_t2p_l7_cf2c831fd4_2.get()
                        value_80 = -(1.0)
                        value_81 = -(1.0)
                        value_82 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_717_159bc6ba4f(value_79, False, value_80, value_81)
                        local_t2p_l16_0ee134e0ea_82 = _roots.bind(_Cell(value_82))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l16_0ee134e0ea_82)
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                def value_87():
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__788dde63fe(state)
                    def clone():
                        return value_87()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__788dde63fe, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__788dde63fe), (state, ))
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

def fn_t2p_rt_browser_program_ts_jsBrowserAddIn_4bd7316af2(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserAddIn_4bd7316af2"
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l19_4c1a73dcb3_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l19_4c1a73dcb3_3)
                    value_6 = value_5
                local_t2p_l20_414de710bd_6 = value_6
                _roots.scopes[-1].append(local_t2p_l20_414de710bd_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = state.global_t2p_rt_browser_program_ts_indexScripts_4_287fb4c923.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l20_414de710bd_6
                if not isinstance(value_8, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_8.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                value_11 = _roots.keep(value_8.entries.get(id(value_9)))
                if value_11 is None:
                    value_12 = value_10
                else:
                    value_12 = value_11[1]
                value_13 = _roots.keep(value_12)
                local_t2p_l21_5df930dc86_13 = value_13
                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l21_5df930dc86_13
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l18_8601e4b9fd_1.get()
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
                value_20 = state.global_t2p_rt_browser_program_ts_indexScripts_4_287fb4c923.get()
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l21_5df930dc86_13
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

_linked_fn_t2p_rt_browser_program_ts_startIndexScri_4bf025224d = False
def fn_t2p_rt_browser_program_ts_startIndexScri_4bf025224d(state, local_t2p_l22_ac72df1520_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_startIndexScri_4bf025224d"
    global _linked_fn_t2p_rt_browser_program_ts_startIndexScri_4bf025224d, unit_5f1acd6a945c, unit_ac73ed8aef22, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_program_ts_startIndexScri_4bf025224d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_program_ts_startIndexScri_4bf025224d = True
    with state._heap.frame(state, (local_t2p_l22_ac72df1520_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l23_70c7383ef8_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l23_70c7383ef8_2)
                    value_5 = value_4
                local_t2p_l24_80c640f929_5 = value_5
                _roots.scopes[-1].append(local_t2p_l24_80c640f929_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_browser_program_ts_indexScripts_4_287fb4c923.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l22_ac72df1520_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l24_80c640f929_5
                if not isinstance(value_7, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                value_10 = _roots.keep(value_7.entries.get(id(value_8)))
                if value_10 is None:
                    value_11 = value_9
                else:
                    value_11 = value_10[1]
                value_12 = _roots.keep(value_11)
                local_t2p_l25_e68f9c066f_12 = value_12
                _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l26_3953cfda15_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_15 = local_t2p_l26_3953cfda15_13
                            value_16 = local_t2p_l25_e68f9c066f_12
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
                                    value_23 = local_t2p_l25_e68f9c066f_12
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = local_t2p_l26_3953cfda15_13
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
                                    local_t2p_l27_bbe1d21ecf_28 = value_28
                                    _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_28)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l27_bbe1d21ecf_28
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = (value_31._fields[7].get() if value_31._addressed & (1 << 7) else value_31._fields[7])
                                    if value_32:
                                        def value_33():
                                            nonlocal local_t2p_l26_3953cfda15_13
                                            with _roots.heap.statement_context:
                                                value_34 = _Cell("t2p: asynchronous index scripts require a document loading policy")
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_34)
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
                                    value_36 = local_t2p_l27_bbe1d21ecf_28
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
                                    value_39 = local_t2p_l27_bbe1d21ecf_28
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
                                value_42 = local_t2p_l26_3953cfda15_13
                                value_43 = value_42 + 1.0
                                local_t2p_l26_3953cfda15_13 = value_43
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0 = False
def fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserAddSc_94eb0627e0 = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l31_c45a39a612_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l31_c45a39a612_4)
                    value_7 = value_6
                local_t2p_l32_adacdc6612_7 = value_7
                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = state.global_t2p_rt_browser_program_ts_scriptResource_58de207133.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l28_fa5f01525c_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l32_adacdc6612_7
                if not isinstance(value_9, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_9.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
                value_12 = _roots.keep(value_9.entries.get(id(value_10)))
                if value_12 is None:
                    value_13 = value_11
                else:
                    value_13 = value_12[1]
                value_14 = _roots.keep(value_13)
                local_t2p_l33_2273933e52_14 = value_14
                _roots.scopes[-1].append(local_t2p_l33_2273933e52_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l34_ff37ecc8ca_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l34_ff37ecc8ca_15
                            value_18 = local_t2p_l33_2273933e52_14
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
                                value_25 = local_t2p_l33_2273933e52_14
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l34_ff37ecc8ca_15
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
                                value_33 = local_t2p_l30_f4b3324412_2.get()
                                value_34 = value_32 == value_33
                                if value_34:
                                    with _roots.heap.statement_context:
                                        value_35 = _Cell("t2p: duplicate document script URL")
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_35)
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
                                value_37 = local_t2p_l34_ff37ecc8ca_15
                                value_38 = value_37 + 1.0
                                local_t2p_l34_ff37ecc8ca_15 = value_38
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
                value_39 = local_t2p_l30_f4b3324412_2.get()
                value_40 = value_39 == ""
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l29_4c5d1997b2_1.get()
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
                        value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_45)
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
                value_47 = local_t2p_l33_2273933e52_14
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    try:
                        value_49 = local_t2p_l30_f4b3324412_2.get()
                        value_50 = local_t2p_l29_4c5d1997b2_1.get()
                        value_51 = Type_t2p_rt_browser_program_ts_ScriptResource_2f64c21115(value_49, value_50)
                        local_t2p_l35_b2aa569bbd_51 = _roots.bind(_Cell(value_51))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l35_b2aa569bbd_51)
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
                value_57 = state.global_t2p_rt_browser_program_ts_scriptResource_58de207133.get()
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l28_fa5f01525c_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l33_2273933e52_14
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserScrip_9e14f45c82 = False
def fn_t2p_rt_browser_program_ts_jsBrowserScrip_9e14f45c82(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserScrip_9e14f45c82"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserScrip_9e14f45c82, unit_5194114b9483, unit_63336971e538, unit_6ffdcae5cc9e
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserScrip_9e14f45c82:
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_web.runtime.units.runtime_source import browser_window_71fa5c7de4 as unit_6ffdcae5cc9e
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserScrip_9e14f45c82 = True
    with state._heap.frame(state, (local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l38_1ba6fabe56_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l38_1ba6fabe56_3)
                    value_6 = value_5
                local_t2p_l39_f5e4bdac94_6 = value_6
                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = state.global_t2p_rt_browser_program_ts_scriptResource_58de207133.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l37_91a9f6584d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l39_f5e4bdac94_6
                if not isinstance(value_8, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_8.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                value_11 = _roots.keep(value_8.entries.get(id(value_9)))
                if value_11 is None:
                    value_12 = value_10
                else:
                    value_12 = value_11[1]
                value_13 = _roots.keep(value_12)
                local_t2p_l40_8779ef86a9_13 = value_13
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l40_8779ef86a9_13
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
                        value_21 = local_t2p_l36_817f2a98e4_0.get()
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l36_817f2a98e4_0.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("workspace.invalid")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_ac52a4d149(state, value_24, value_28, value_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l36_817f2a98e4_0.get()
                        _stmt_stack[-1].append(value_31)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_128b764a3b(state, value_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l36_817f2a98e4_0.get()
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1(state, value_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l36_817f2a98e4_0.get()
                        _stmt_stack[-1].append(value_41)
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = (value_42._fields[10].get() if value_42._addressed & (1 << 10) else value_42._fields[10])
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3ee6e9232e(state, value_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l36_817f2a98e4_0.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = fn_t2p_rt_browser_program_ts_installDocumen_72686a760c(state, value_47)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l36_817f2a98e4_0.get()
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                local_t2p_l41_2e65edf862_53 = value_53
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_53)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_55 = local_t2p_l41_2e65edf862_53
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                value_59 = len(value_58.cells)
                value_60 = int(value_59) & ((1 << 64) - 1)
                value_61 = float(value_60)
                local_t2p_l42_cf6373f4d7_61 = value_61
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_63 = _Vector([], 0)
                        local_t2p_l43_afdf41e8b9_63 = _roots.bind(_Cell(value_63))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = _roots.keep(local_t2p_l43_afdf41e8b9_63)
                    value_66 = value_65
                local_t2p_l44_98e87f3811_66 = value_66
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_68 = _Vector([], 0)
                        local_t2p_l45_43479e4ff3_68 = _roots.bind(_Cell(value_68))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = _roots.keep(local_t2p_l45_43479e4ff3_68)
                    value_71 = value_70
                local_t2p_l46_1d7e83e9bb_71 = value_71
                _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_71)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l36_817f2a98e4_0.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l40_8779ef86a9_13
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l41_2e65edf862_53
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l42_cf6373f4d7_61
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l44_98e87f3811_66
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l46_1d7e83e9bb_71
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                def value_85(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__92392f447d(state, capture0, capture1, capture2, capture3, capture4, capture5)
                    def clone():
                        value_86 = capture0.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture1.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture2.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture3.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture4.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture5.get()
                        value_97 = _Cell(value_96)
                        return value_85(value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__92392f447d, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__92392f447d), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_98 = _roots.keep(value_85(value_74, value_76, value_78, value_80, value_82, value_84))
                _roots.operands[0].append(value_98)
                return value_98
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_program_ts_diagnostic_787_96c807cd39 = False
def fn_t2p_rt_browser_program_ts_diagnostic_787_96c807cd39(state, local_t2p_l47_e24738c294_0) -> str:
    "Generated function: fn_t2p_rt_browser_program_ts_diagnostic_787_96c807cd39"
    global _linked_fn_t2p_rt_browser_program_ts_diagnostic_787_96c807cd39, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_program_ts_diagnostic_787_96c807cd39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_program_ts_diagnostic_787_96c807cd39 = True
    with state._heap.frame(state, (local_t2p_l47_e24738c294_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l47_e24738c294_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsLogString_363687____4b20fa9c87(state, value_6)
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
            with _roots.heap.statement_context:
                value_8 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                value_13 = value_12 == 12
                if value_13:
                    with _roots.heap.scope_context:
                        try:
                            value_14 = local_t2p_l47_e24738c294_0.get()
                            if value_14.tag != 7:
                                raise PortableFault(1, None)
                            value_15 = value_14._read(0)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                            local_t2p_l48_6e13c3f6c3_17 = _roots.bind(_Cell(value_17))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l49_dfa465f779_18 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_20 = local_t2p_l49_dfa465f779_18
                                        value_21 = local_t2p_l48_6e13c3f6c3_17.get()
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        value_23 = len(value_22.cells)
                                        value_24 = int(value_23) & ((1 << 64) - 1)
                                        value_25 = float(value_24)
                                        value_26 = value_20 < value_25
                                        value_27 = value_26
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_27:
                                        break
                                    try:
                                        def value_28():
                                            nonlocal local_t2p_l49_dfa465f779_18
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_29 = local_t2p_l48_6e13c3f6c3_17.get()
                                                    if value_29 is None:
                                                        raise PortableFault(1, None)
                                                    value_30 = value_29.get()
                                                    value_31 = local_t2p_l49_dfa465f779_18
                                                    value_32 = value_31
                                                    if math.isnan(value_32):
                                                        value_32 = 0
                                                    elif math.isinf(value_32):
                                                        value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                                    else:
                                                        value_32 = int(value_32)
                                                    value_33 = int(value_32) & ((1 << 64) - 1)
                                                    if value_33 < 0 or value_33 >= len(value_30.cells):
                                                        raise PortableFault(1, None)
                                                    value_34 = value_30.cells[value_33].get()
                                                    local_t2p_l50_a93244f920_34 = value_34
                                                    _roots.scopes[-1].append(local_t2p_l50_a93244f920_34)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_36 = local_t2p_l50_a93244f920_34
                                                    if value_36 is None:
                                                        raise PortableFault(1, None)
                                                    value_37 = value_36.get()
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = value_38.tag
                                                    value_40 = value_39 == 4
                                                    value_41 = value_40
                                                    if value_40:
                                                        value_42 = local_t2p_l50_a93244f920_34
                                                        if value_42 is None:
                                                            raise PortableFault(1, None)
                                                        value_43 = value_42.get()
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                                                        _stmt_stack[-1].append(value_44)
                                                        if value_44.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_45 = value_44._read(0)
                                                        value_46 = value_45 == "message"
                                                        value_41 = value_46
                                                    value_47 = value_41
                                                    if value_41:
                                                        value_48 = local_t2p_l50_a93244f920_34
                                                        if value_48 is None:
                                                            raise PortableFault(1, None)
                                                        value_49 = value_48.get()
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = (value_49._fields[4].get() if value_49._addressed & (1 << 4) else value_49._fields[4])
                                                        value_51 = not (value_50)
                                                        value_47 = value_51
                                                    value_52 = value_47
                                                    if value_47:
                                                        value_53 = local_t2p_l50_a93244f920_34
                                                        if value_53 is None:
                                                            raise PortableFault(1, None)
                                                        value_54 = value_53.get()
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = value_55.tag
                                                        value_57 = value_56 == 4
                                                        value_52 = value_57
                                                    if value_52:
                                                        with _roots.heap.statement_context:
                                                            value_58 = local_t2p_l50_a93244f920_34
                                                            if value_58 is None:
                                                                raise PortableFault(1, None)
                                                            value_59 = value_58.get()
                                                            _stmt_stack[-1].append(value_59)
                                                            value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                                                            _stmt_stack[-1].append(value_60)
                                                            if value_60.tag != 4:
                                                                raise PortableFault(1, None)
                                                            value_61 = value_60._read(0)
                                                            value_62 = "Error: " + value_61
                                                            return (value_62,)
                                                    else:
                                                        pass
                                        _forwarded = value_28()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_63():
                                            nonlocal local_t2p_l49_dfa465f779_18
                                            try:
                                                value_64 = local_t2p_l49_dfa465f779_18
                                                value_65 = value_64 + 1.0
                                                local_t2p_l49_dfa465f779_18 = value_65
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_63()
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserDiagn_07014c8603 = False
def fn_t2p_rt_browser_program_ts_jsBrowserDiagn_07014c8603(state):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserDiagn_07014c8603"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserDiagn_07014c8603, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserDiagn_07014c8603:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserDiagn_07014c8603 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("browser console")
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Cell("error")
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l51_495981ac44_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l51_495981ac44_5)
                    value_8 = value_7
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsHostObject_21574____bfc507b52f(state, value_2, value_3, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l52_4223434bf1_11 = value_11
                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l52_4223434bf1_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("error")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("error")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                def value_18():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__5f581cb577(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_18()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__5f581cb577, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__5f581cb577), (state, ))
                value_19 = _roots.keep(value_18())
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_16, value_17, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_14, value_15, value_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l52_4223434bf1_11
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn_t2p_rt_browser_program_ts_standard_8712__b350affa96 = False
def fn_t2p_rt_browser_program_ts_standard_8712__b350affa96(state, local_t2p_l53_5fc9cb59f5_0):
    "Generated function: fn_t2p_rt_browser_program_ts_standard_8712__b350affa96"
    global _linked_fn_t2p_rt_browser_program_ts_standard_8712__b350affa96, unit_7687066f878b, unit_ac73ed8aef22, unit_cda52676dcd1
    if not _linked_fn_t2p_rt_browser_program_ts_standard_8712__b350affa96:
        from pcc_js.runtime.units.runtime_source import standard_globals_36d2477e07 as unit_7687066f878b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_web_crypto_59afb58d5e as unit_cda52676dcd1
        _linked_fn_t2p_rt_browser_program_ts_standard_8712__b350affa96 = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l53_5fc9cb59f5_0.get()
                value_3 = value_2 == "console"
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = fn_t2p_rt_browser_program_ts_jsBrowserDiagn_07014c8603(state)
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
                value_5 = local_t2p_l53_5fc9cb59f5_0.get()
                value_6 = value_5 == "URL"
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = fn_t2p_rt_browser_program_ts_browserEndpoin_ea14aa27b7(state)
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
                value_8 = local_t2p_l53_5fc9cb59f5_0.get()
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
                value_11 = local_t2p_l53_5fc9cb59f5_0.get()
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
                value_14 = local_t2p_l53_5fc9cb59f5_0.get()
                value_15 = value_14 == "Int32Array"
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l53_5fc9cb59f5_0.get()
                    value_18 = value_17 == "Uint32Array"
                    value_16 = value_18
                value_19 = value_16
                if not value_16:
                    value_20 = local_t2p_l53_5fc9cb59f5_0.get()
                    value_21 = value_20 == "Float64Array"
                    value_19 = value_21
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l53_5fc9cb59f5_0.get()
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
                value_25 = local_t2p_l53_5fc9cb59f5_0.get()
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
                value_29 = local_t2p_l53_5fc9cb59f5_0.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l54_0591951947_31 = value_31
                _roots.scopes[-1].append(local_t2p_l54_0591951947_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l54_0591951947_31
                value_34 = value_33.tag
                value_35 = value_34 == 0
                if value_35:
                    value_37 = local_t2p_l53_5fc9cb59f5_0.get()
                    value_38 = "t2p: source browser global needs its original provider: " + value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_36 = value_40
                else:
                    value_41 = local_t2p_l54_0591951947_31
                    value_36 = value_41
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

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_155b907c63(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, local_t2p_l58_6c79e4146d_3):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_155b907c63"
    with state._heap.frame(state, (local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, local_t2p_l58_6c79e4146d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l55_88de113ff7_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l56_3eec12e389_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l57_b6d032597d_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l58_6c79e4146d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__911c740a87(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_13()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__911c740a87, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__911c740a87), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_browser_program_ts_jsBrowserProgr_53d8576144(state, value_6, value_8, value_10, value_12, value_15)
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

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_53d8576144(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3, local_t2p_l63_db453540ac_4):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_53d8576144"
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3, local_t2p_l63_db453540ac_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l60_9f8a8b22eb_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l61_2f58a2b6a6_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l62_b3013a9588_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l63_db453540ac_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__94c4314c96(state, _Cell(argument0))
                    def clone():
                        return value_16()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__94c4314c96, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__94c4314c96), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_browser_program_ts_jsBrowserProgr_c7c2a5ffb6(state, value_7, value_9, value_11, value_13, value_15, value_18)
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_c7c2a5ffb6 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_c7c2a5ffb6(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, local_t2p_l67_c324e1f797_3, local_t2p_l68_7c1e8a52bd_4, local_t2p_l69_b7c6e616fa_5):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_c7c2a5ffb6"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_c7c2a5ffb6, unit_09f79c5009ca, unit_1724ceb56ad6, unit_7c4329879645, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_c7c2a5ffb6:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_6 as unit_7c4329879645
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_c7c2a5ffb6 = True
    with state._heap.frame(state, (local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, local_t2p_l67_c324e1f797_3, local_t2p_l68_7c1e8a52bd_4, local_t2p_l69_b7c6e616fa_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l64_adcd6ff785_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l67_c324e1f797_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_program_ts_standard_8712__b350affa96(state, _Cell(argument0))
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_browser_program_ts_standard_8712__b350affa96, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_standard_8712__b350affa96), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_jsBrows_7e7c484f8d(state, value_8, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l70_df915044d4_14 = value_14
                _roots.scopes[-1].append(local_t2p_l70_df915044d4_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l70_df915044d4_14
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                local_t2p_l71_410ee583b3_20 = value_20
                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l70_df915044d4_14
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l66_5e235f308e_2.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_jsBrows_b3b1741f62(state, value_23, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l72_8a8b358134_26 = value_26
                _roots.scopes[-1].append(local_t2p_l72_8a8b358134_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = None
                try:
                    value_30 = local_t2p_l70_df915044d4_14
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    value_29 = value_33
                except PortableFault as value_34:
                    value_28 = value_34
                    value_29 = None
                value_35 = local_t2p_l68_7c1e8a52bd_4.get()
                if value_28 is not None:
                    raise value_28
                value_29._cell(1).value = value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = None
                try:
                    value_38 = local_t2p_l70_df915044d4_14
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = (value_39._fields[3].get() if value_39._addressed & (1 << 3) else value_39._fields[3])
                    _stmt_stack[-1].append(value_40)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_37 = value_41
                except PortableFault as value_42:
                    value_36 = value_42
                    value_37 = None
                value_43 = local_t2p_l71_410ee583b3_20
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__a6bac58e64(state, capture0, _Cell(argument1))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _storage._copy_e18b50ad06c684(value_46, True)
                        value_48 = _Cell(value_47)
                        return value_45(value_48)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__a6bac58e64, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__a6bac58e64), (state, capture0,))
                value_49 = _roots.keep(value_45(value_44))
                if value_36 is not None:
                    raise value_36
                value_37._cell(6).value = value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_52 = local_t2p_l69_b7c6e616fa_5.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l70_df915044d4_14
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_52.invoke(value_53)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l70_df915044d4_14
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l65_f9c133897b_1.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l66_5e235f308e_2.get()
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = fn_t2p_rt_browser_program_ts_attachSheets_3_8d6a26806d(state, value_56, value_58, value_60)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_62 = local_t2p_l70_df915044d4_14
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = (value_63._fields[11].get() if value_63._addressed & (1 << 11) else value_63._fields[11])
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l70_df915044d4_14
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                _stmt_stack[-1].append(value_67)
                                value_68 = (value_67._fields[11].get() if value_67._addressed & (1 << 11) else value_67._fields[11])
                                _stmt_stack[-1].append(value_68)
                                if value_68 is None:
                                    raise PortableFault(1, None)
                                value_69 = value_68.get()
                                _stmt_stack[-1].append(value_69)
                                value_70 = (value_69._fields[6].get() if value_69._addressed & (1 << 6) else value_69._fields[6])
                                _stmt_stack[-1].append(value_70)
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70.invoke()
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0(state, value_65, value_72)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l71_410ee583b3_20
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = local_t2p_l65_f9c133897b_1.get()
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                def value_78(capture0):
                                    def invoke():
                                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__a90791bca5(state, capture0)
                                    def clone():
                                        value_79 = capture0.get()
                                        value_80 = _Cell(value_79)
                                        return value_78(value_80)
                                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__a90791bca5, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__a90791bca5), (state, capture0,))
                                value_81 = _roots.keep(value_78(value_77))
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_bf518388ca(state, value_75, value_82)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l73_0c46b7f83c_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_83)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_85 = local_t2p_l70_df915044d4_14
                                        value_86 = local_t2p_l72_8a8b358134_26
                                        value_87 = local_t2p_l73_0c46b7f83c_83
                                        value_88 = Type_t2p_rt_browser_program_ts_JsBrowserProgr_5900e92fa8(value_85, value_86, value_87)
                                        local_t2p_l74_dfd2936577_88 = _roots.bind(_Cell(value_88))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_90 = _roots.keep(local_t2p_l74_dfd2936577_88)
                                    value_91 = value_90
                                raise _Return(value_91)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_51:
                        if value_51.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l75_8904cfc5f1_91 = _roots.bind(_Cell(value_51.value))
                                _stmt_stack.append([])
                                try:
                                    value_93 = local_t2p_l70_df915044d4_14
                                    if value_93 is None:
                                        raise PortableFault(1, None)
                                    value_94 = value_93.get()
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = (value_94._fields[16].get() if value_94._addressed & (1 << 16) else value_94._fields[16])
                                    _stmt_stack[-1].append(value_95)
                                    if value_95 is None:
                                        raise PortableFault(1, None)
                                    value_96 = value_95.invoke()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l75_8904cfc5f1_91.get()
                                    _stmt_stack[-1].append(value_97)
                                    raise _Thrown("_exception_e18b50ad06c684", value_97, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_51:
                    value_50 = value_51
                if not isinstance(value_50, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_50):
                            pass
                    except BaseException as value_51:
                        value_50 = value_51
                if value_50 is not None:
                    raise value_50
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_556ca0e379(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_556ca0e379"
    with state._heap.frame(state, (local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l76_7abea40ec6_0.get()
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
                value_11 = local_t2p_l76_7abea40ec6_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l77_93acd82ba8_1.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l78_74f2c69a00_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__8ec6e6c042(state, capture0, capture1, capture2)
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture2.get()
                        value_23 = _Cell(value_22)
                        return value_17(value_19, value_21, value_23)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__8ec6e6c042, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__8ec6e6c042), (state, capture0, capture1, capture2,))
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_6067cecac0 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_6067cecac0(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_6067cecac0"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_6067cecac0, unit_4e0e3de72375
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_6067cecac0:
        from pcc_web.runtime.units.runtime_source import browser_media_c10fec1b50 as unit_4e0e3de72375
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_6067cecac0 = True
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l81_ac80d6242e_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l81_ac80d6242e_2
                            value_5 = local_t2p_l79_e582939d8a_0.get()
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
                                    value_18 = local_t2p_l79_e582939d8a_0.get()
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
                                    value_24 = local_t2p_l81_ac80d6242e_2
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
                                value_32 = local_t2p_l80_57d75c6e32_1.get()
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
                                value_33 = local_t2p_l81_ac80d6242e_2
                                value_34 = value_33 + 1.0
                                local_t2p_l81_ac80d6242e_2 = value_34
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
                value_35 = local_t2p_l79_e582939d8a_0.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l80_57d75c6e32_1.get()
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
                value_42 = local_t2p_l79_e582939d8a_0.get()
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_62113ce961 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_62113ce961(state, local_t2p_l82_620cd159b2_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_62113ce961"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_62113ce961, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_62113ce961:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_62113ce961 = True
    with state._heap.frame(state, (local_t2p_l82_620cd159b2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l82_620cd159b2_0.get()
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
                local_t2p_l83_8862fa430a_14 = value_14
                _roots.scopes[-1].append(local_t2p_l83_8862fa430a_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l82_620cd159b2_0.get()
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
                value_23 = local_t2p_l82_620cd159b2_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l83_8862fa430a_14
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__3fa53f1139(state, capture0, capture1)
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__3fa53f1139, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__3fa53f1139), (state, capture0, capture1,))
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

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_eeee181d2c(state, local_t2p_l84_b80febd6a6_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_eeee181d2c"
    with state._heap.frame(state, (local_t2p_l84_b80febd6a6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l84_b80febd6a6_0.get()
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_3798f795d8 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_3798f795d8(state, local_t2p_l85_d19e62c43f_0) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_3798f795d8"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_3798f795d8, unit_e90ebee151f7
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_3798f795d8:
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_3798f795d8 = True
    with state._heap.frame(state, (local_t2p_l85_d19e62c43f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l85_d19e62c43f_0.get()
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
                    value_10 = local_t2p_l85_d19e62c43f_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = fn_t2p_rt_browser_program_ts_documentRespon_51c0ad643e(state, value_13)
                    value_9 = value_14
                value_15 = value_9
                if not value_9:
                    value_16 = local_t2p_l85_d19e62c43f_0.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = fn_t2p_rt_browser_program_ts_documentSocket_50c7b3ccd2(state, value_19)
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_c3b52aa1a8 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_c3b52aa1a8(state, local_t2p_l86_e42fdd540d_0) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_c3b52aa1a8"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_c3b52aa1a8, unit_58fc1b143dd3
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_c3b52aa1a8:
        from pcc_web.runtime.units.runtime_source import browser_images_7984f087ec as unit_58fc1b143dd3
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_c3b52aa1a8 = True
    with state._heap.frame(state, (local_t2p_l86_e42fdd540d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l86_e42fdd540d_0.get()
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

_linked_fn_t2p_rt_browser_program_ts_resolveEndpoin_96b886a30d = False
def fn_t2p_rt_browser_program_ts_resolveEndpoin_96b886a30d(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2):
    "Generated function: fn_t2p_rt_browser_program_ts_resolveEndpoin_96b886a30d"
    global _linked_fn_t2p_rt_browser_program_ts_resolveEndpoin_96b886a30d, unit_232313f05355, unit_244ecdbd82c0, unit_7449eb4eecac, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_program_ts_resolveEndpoin_96b886a30d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import node_http_location_984addf571 as unit_244ecdbd82c0
        from pcc_node_runtime.runtime.units.runtime_source import node_file_location_ca40e09c15 as unit_7449eb4eecac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_program_ts_resolveEndpoin_96b886a30d = True
    with state._heap.frame(state, (local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l88_53a4f681e3_1.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l90_7eadb0def4_7 = value_7
                _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l89_8ab40717a2_2.get()
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l90_7eadb0def4_7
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
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_15)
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
                value_17 = local_t2p_l87_b8501ed3b0_0.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l91_73f9084c56_20 = value_20
                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l91_73f9084c56_20
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l89_8ab40717a2_2.get()
                    value_27 = not (value_26)
                    value_25 = value_27
                if value_25:
                    try:
                        value_28 = local_t2p_l91_73f9084c56_20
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
                value_29 = local_t2p_l90_7eadb0def4_7
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
                value_32 = value_31 != ""
                value_33 = value_32
                if not value_32:
                    value_34 = local_t2p_l90_7eadb0def4_7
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
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_38)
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
                value_40 = local_t2p_l87_b8501ed3b0_0.get()
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_7449eb4eecac.fn_t2p_rt_node_file_location_ts_urlInputUni_a4d770f6da(state, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l92_887e886a3b_42 = value_42
                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l92_887e886a3b_42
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
                value_48 = local_t2p_l92_887e886a3b_42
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
                local_t2p_l93_bae8f70828_59 = value_59
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l92_887e886a3b_42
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
                    value_69 = local_t2p_l92_887e886a3b_42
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
                local_t2p_l94_457d2acd90_73 = value_67
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l94_457d2acd90_73
                value_76 = value_75 == 47.0
                value_77 = value_76
                if not value_76:
                    value_78 = local_t2p_l94_457d2acd90_73
                    value_79 = value_78 == 92.0
                    value_77 = value_79
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l92_887e886a3b_42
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
                            value_87 = local_t2p_l92_887e886a3b_42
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
                                value_94 = local_t2p_l92_887e886a3b_42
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
                                value_100 = local_t2p_l90_7eadb0def4_7
                                if value_100 is None:
                                    raise PortableFault(1, None)
                                value_101 = value_100.get()
                                _stmt_stack[-1].append(value_101)
                                value_102 = (value_101._fields[2].get() if value_101._addressed & (1 << 2) else value_101._fields[2])
                                value_103 = local_t2p_l93_bae8f70828_59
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
                        value_108 = local_t2p_l90_7eadb0def4_7
                        if value_108 is None:
                            raise PortableFault(1, None)
                        value_109 = value_108.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = (value_109._fields[11].get() if value_109._addressed & (1 << 11) else value_109._fields[11])
                        value_111 = local_t2p_l93_bae8f70828_59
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
                value_116 = local_t2p_l92_887e886a3b_42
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
                    value_123 = local_t2p_l94_457d2acd90_73
                    value_124 = value_123 == 35.0
                    value_122 = value_124
                if value_122:
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l90_7eadb0def4_7
                        if value_125 is None:
                            raise PortableFault(1, None)
                        value_126 = value_125.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = (value_126._fields[11].get() if value_126._addressed & (1 << 11) else value_126._fields[11])
                        value_128 = local_t2p_l90_7eadb0def4_7
                        if value_128 is None:
                            raise PortableFault(1, None)
                        value_129 = value_128.get()
                        _stmt_stack[-1].append(value_129)
                        value_130 = (value_129._fields[8].get() if value_129._addressed & (1 << 8) else value_129._fields[8])
                        value_131 = value_127 + value_130
                        value_132 = local_t2p_l90_7eadb0def4_7
                        if value_132 is None:
                            raise PortableFault(1, None)
                        value_133 = value_132.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = (value_133._fields[9].get() if value_133._addressed & (1 << 9) else value_133._fields[9])
                        value_135 = value_131 + value_134
                        value_136 = local_t2p_l93_bae8f70828_59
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
                value_141 = local_t2p_l94_457d2acd90_73
                value_142 = value_141 == 63.0
                if value_142:
                    _stmt_stack.append([])
                    try:
                        value_143 = local_t2p_l90_7eadb0def4_7
                        if value_143 is None:
                            raise PortableFault(1, None)
                        value_144 = value_143.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = (value_144._fields[11].get() if value_144._addressed & (1 << 11) else value_144._fields[11])
                        value_146 = local_t2p_l90_7eadb0def4_7
                        if value_146 is None:
                            raise PortableFault(1, None)
                        value_147 = value_146.get()
                        _stmt_stack[-1].append(value_147)
                        value_148 = (value_147._fields[8].get() if value_147._addressed & (1 << 8) else value_147._fields[8])
                        value_149 = value_145 + value_148
                        value_150 = local_t2p_l93_bae8f70828_59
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
                    local_t2p_l95_83189293b8_154 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_156 = local_t2p_l95_83189293b8_154
                            value_157 = local_t2p_l92_887e886a3b_42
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
                                value_164 = local_t2p_l92_887e886a3b_42
                                if value_164 is None:
                                    raise PortableFault(1, None)
                                value_165 = value_164.get()
                                _stmt_stack[-1].append(value_165)
                                value_166 = local_t2p_l95_83189293b8_154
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
                                    value_172 = local_t2p_l92_887e886a3b_42
                                    if value_172 is None:
                                        raise PortableFault(1, None)
                                    value_173 = value_172.get()
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = local_t2p_l95_83189293b8_154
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
                                    value_180 = local_t2p_l92_887e886a3b_42
                                    if value_180 is None:
                                        raise PortableFault(1, None)
                                    value_181 = value_180.get()
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = local_t2p_l95_83189293b8_154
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
                                    value_188 = local_t2p_l92_887e886a3b_42
                                    if value_188 is None:
                                        raise PortableFault(1, None)
                                    value_189 = value_188.get()
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = local_t2p_l95_83189293b8_154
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
                                value_195 = local_t2p_l92_887e886a3b_42
                                if value_195 is None:
                                    raise PortableFault(1, None)
                                value_196 = value_195.get()
                                _stmt_stack[-1].append(value_196)
                                value_197 = local_t2p_l95_83189293b8_154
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
                                        value_203 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_202)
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
                                value_204 = local_t2p_l95_83189293b8_154
                                value_205 = value_204 + 1.0
                                local_t2p_l95_83189293b8_154 = value_205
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
                        value_206 = local_t2p_l90_7eadb0def4_7
                        if value_206 is None:
                            raise PortableFault(1, None)
                        value_207 = value_206.get()
                        value_208 = (value_207._fields[8].get() if value_207._addressed & (1 << 8) else value_207._fields[8])
                        value_209 = value_208.encode('utf-16-le')
                        def value_210(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_211 = value_210(value_209)
                        local_t2p_l96_15cb31a92e_211 = _roots.bind(_Cell(value_211))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_213 = _roots.keep(local_t2p_l96_15cb31a92e_211)
                    value_214 = value_213
                local_t2p_l97_710aa6b62f_214 = value_214
                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_214)
            except (_Return, _Thrown) as _stmt_error:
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
                value_216 = local_t2p_l97_710aa6b62f_214
                if value_216 is None:
                    raise PortableFault(1, None)
                value_217 = value_216.get()
                value_218 = len(value_217.cells)
                value_219 = int(value_218) & ((1 << 64) - 1)
                value_220 = float(value_219)
                local_t2p_l98_fb80d8a83a_220 = value_220
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_222 = local_t2p_l98_fb80d8a83a_220
                        value_223 = value_222 > 0.0
                        value_224 = value_223
                        if value_223:
                            value_225 = local_t2p_l97_710aa6b62f_214
                            if value_225 is None:
                                raise PortableFault(1, None)
                            value_226 = value_225.get()
                            value_227 = local_t2p_l98_fb80d8a83a_220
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
                            value_234 = local_t2p_l98_fb80d8a83a_220
                            value_235 = value_234 - 1.0
                            local_t2p_l98_fb80d8a83a_220 = value_235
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
                value_236 = local_t2p_l90_7eadb0def4_7
                if value_236 is None:
                    raise PortableFault(1, None)
                value_237 = value_236.get()
                _stmt_stack[-1].append(value_237)
                value_238 = (value_237._fields[11].get() if value_237._addressed & (1 << 11) else value_237._fields[11])
                value_239 = local_t2p_l97_710aa6b62f_214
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
                value_243 = local_t2p_l98_fb80d8a83a_220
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
                value_252 = local_t2p_l93_bae8f70828_59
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

_linked_fn_t2p_rt_browser_program_ts_browserEndpoin_ea14aa27b7 = False
def fn_t2p_rt_browser_program_ts_browserEndpoin_ea14aa27b7(state):
    "Generated function: fn_t2p_rt_browser_program_ts_browserEndpoin_ea14aa27b7"
    global _linked_fn_t2p_rt_browser_program_ts_browserEndpoin_ea14aa27b7, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_program_ts_browserEndpoin_ea14aa27b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_program_ts_browserEndpoin_ea14aa27b7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l99_92f082e013_1 = value_1
                _roots.scopes[-1].append(local_t2p_l99_92f082e013_1)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
                value_7 = _Cell("URL.prototype")
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Cell("searchParams")
                        value_9 = _Vector([value_8], 1)
                        local_t2p_l100_b145b592de_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l100_b145b592de_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPartialHostObject_22032_7deaa2c3e4(state, value_6, value_7, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l101_11840e347f_14 = value_14
                _roots.scopes[-1].append(local_t2p_l101_11840e347f_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__1cc9803293(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_18()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__1cc9803293, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__1cc9803293), (state, ))
                value_19 = _roots.keep(value_18())
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l99_92f082e013_1
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__4308b9437a(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _Cell(value_24)
                        return value_23(value_25)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__4308b9437a, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__4308b9437a), (state, capture0,))
                value_26 = _roots.keep(value_23(value_22))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("function URL() { [native code] }")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSourceHostFunction_8437_76287ef64f(state, value_16, value_17, value_20, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l102_cfdbf1cea5_29 = value_29
                _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l102_cfdbf1cea5_29
                value_32 = value_31.tag
                value_33 = value_32 != 7
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l101_11840e347f_14
                    value_36 = value_35.tag
                    value_37 = value_36 != 7
                    value_34 = value_37
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_38 = _Cell("t2p: missing URL prototype")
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l102_cfdbf1cea5_29
                if value_40.tag != 7:
                    raise PortableFault(1, None)
                value_41 = value_40._read(0)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("prototype")
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l101_11840e347f_14
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(False)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_42, value_43, value_45, value_46, value_47, value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l101_11840e347f_14
                if value_50.tag != 7:
                    raise PortableFault(1, None)
                value_51 = value_50._read(0)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("constructor")
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l102_cfdbf1cea5_29
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_52, value_53, value_55, value_56, value_57, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l101_11840e347f_14
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_62 = _Cell("toStringTag")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell("toPrimitive")
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _roots.keep(_Vector([value_64, value_67], 2))
                        local_t2p_l103_c6600a5705_68 = _roots.bind(_Cell(value_68))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = _roots.keep(local_t2p_l103_c6600a5705_68)
                    value_71 = value_70
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8(state, value_61, value_72)
                _stmt_stack[-1].append(value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l101_11840e347f_14
                if value_74.tag != 7:
                    raise PortableFault(1, None)
                value_75 = value_74._read(0)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_77)
                value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("URL")
                _stmt_stack[-1].append(value_80)
                value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(False)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(True)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_76, value_79, value_82, value_83, value_84, value_85)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_87 = local_t2p_l99_92f082e013_1
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                def value_89(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__3b64ff4b15(state, capture0, _Cell(argument1))
                    def clone():
                        value_90 = capture0.get()
                        value_91 = _Cell(value_90)
                        return value_89(value_91)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__3b64ff4b15, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__3b64ff4b15), (state, capture0,))
                value_92 = _roots.keep(value_89(value_88))
                local_t2p_l104_7e36effbcb_92 = value_92
                _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_92)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_94 = [_Cell(item) for item in ("href", "origin", "protocol", "username", "password", "host", "hostname", "port", "pathname", "search", "hash",)]
                        value_95 = _Vector(value_94, 11)
                        local_t2p_l105_94afa48e74_95 = _roots.bind(_Cell(value_95))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = _roots.keep(local_t2p_l105_94afa48e74_95)
                    value_98 = value_97
                local_t2p_l106_ce297db04e_98 = value_98
                _roots.scopes[-1].append(local_t2p_l106_ce297db04e_98)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l107_4e12ac27c8_99 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_101 = local_t2p_l107_4e12ac27c8_99
                            value_102 = local_t2p_l106_ce297db04e_98
                            if value_102 is None:
                                raise PortableFault(1, None)
                            value_103 = value_102.get()
                            value_104 = len(value_103.cells)
                            value_105 = int(value_104) & ((1 << 64) - 1)
                            value_106 = float(value_105)
                            value_107 = value_101 < value_106
                            value_108 = value_107
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_108:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_109 = local_t2p_l106_ce297db04e_98
                                    if value_109 is None:
                                        raise PortableFault(1, None)
                                    value_110 = value_109.get()
                                    value_111 = local_t2p_l107_4e12ac27c8_99
                                    value_112 = value_111
                                    if math.isnan(value_112):
                                        value_112 = 0
                                    elif math.isinf(value_112):
                                        value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                                    else:
                                        value_112 = int(value_112)
                                    value_113 = int(value_112) & ((1 << 64) - 1)
                                    if value_113 < 0 or value_113 >= len(value_110.cells):
                                        raise PortableFault(1, None)
                                    value_114 = value_110.cells[value_113].get()
                                    local_t2p_l108_d9cd7b3475_114 = value_114
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l108_d9cd7b3475_114
                                    value_117 = "get " + value_116
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = local_t2p_l104_7e36effbcb_92
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = local_t2p_l108_d9cd7b3475_114
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    def value_124(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_browser_program_ts_t2p_static_fn__8d59b1da60(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_125 = capture0.get()
                                            value_126 = value_125.clone() if value_125 is not None else None
                                            value_127 = _Cell(value_126)
                                            value_128 = capture1.get()
                                            value_129 = _Cell(value_128)
                                            return value_124(value_127, value_129)
                                        return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__8d59b1da60, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__8d59b1da60), (state, capture0, capture1,))
                                    value_130 = _roots.keep(value_124(value_121, value_123))
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_118, value_119, value_131)
                                    _stmt_stack[-1].append(value_132)
                                    local_t2p_l109_9cb708f1bd_132 = value_132
                                    _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_132)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_134 = local_t2p_l108_d9cd7b3475_114
                                    value_135 = value_134 == "origin"
                                    if value_135:
                                        value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                        _stmt_stack[-1].append(value_137)
                                        value_136 = value_137
                                    else:
                                        value_138 = local_t2p_l108_d9cd7b3475_114
                                        value_139 = "set " + value_138
                                        value_140 = _Cell(value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = local_t2p_l104_7e36effbcb_92
                                        value_143 = _Cell(value_142)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = local_t2p_l108_d9cd7b3475_114
                                        value_145 = _Cell(value_144)
                                        _stmt_stack[-1].append(value_145)
                                        def value_146(capture0, capture1):
                                            def invoke(argument2, argument3):
                                                return fn_t2p_rt_browser_program_ts_t2p_static_fn__fda72e3aaf(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                value_147 = capture0.get()
                                                value_148 = value_147.clone() if value_147 is not None else None
                                                value_149 = _Cell(value_148)
                                                value_150 = capture1.get()
                                                value_151 = _Cell(value_150)
                                                return value_146(value_149, value_151)
                                            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__fda72e3aaf, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__fda72e3aaf), (state, capture0, capture1,))
                                        value_152 = _roots.keep(value_146(value_143, value_145))
                                        value_153 = _Cell(value_152)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_140, value_141, value_153)
                                        _stmt_stack[-1].append(value_154)
                                        value_136 = value_154
                                    local_t2p_l110_ea352cdc7a_154 = value_136
                                    _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_154)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_156 = local_t2p_l101_11840e347f_14
                                    if value_156.tag != 7:
                                        raise PortableFault(1, None)
                                    value_157 = value_156._read(0)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = local_t2p_l108_d9cd7b3475_114
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = local_t2p_l109_9cb708f1bd_132
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = local_t2p_l110_ea352cdc7a_154
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(True)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_158, value_160, value_162, value_164, value_165)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_167 = local_t2p_l107_4e12ac27c8_99
                                value_168 = value_167 + 1.0
                                local_t2p_l107_4e12ac27c8_99 = value_168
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
                value_169 = local_t2p_l104_7e36effbcb_92
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                def value_171(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__5fbfc9502f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_172 = capture0.get()
                        value_173 = value_172.clone() if value_172 is not None else None
                        value_174 = _Cell(value_173)
                        return value_171(value_174)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__5fbfc9502f, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__5fbfc9502f), (state, capture0,))
                value_175 = _roots.keep(value_171(value_170))
                local_t2p_l111_90fcc95819_175 = value_175
                _roots.scopes[-1].append(local_t2p_l111_90fcc95819_175)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_177 = local_t2p_l101_11840e347f_14
                if value_177.tag != 7:
                    raise PortableFault(1, None)
                value_178 = value_177._read(0)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("toString")
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell("toString")
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(0.0)
                _stmt_stack[-1].append(value_182)
                value_183 = local_t2p_l111_90fcc95819_175
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_181, value_182, value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(True)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(True)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(True)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_179, value_180, value_186, value_187, value_188, value_189)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_191 = local_t2p_l101_11840e347f_14
                if value_191.tag != 7:
                    raise PortableFault(1, None)
                value_192 = value_191._read(0)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell("toJSON")
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell("toJSON")
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(0.0)
                _stmt_stack[-1].append(value_196)
                value_197 = local_t2p_l111_90fcc95819_175
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_195, value_196, value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(True)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(True)
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(True)
                _stmt_stack[-1].append(value_203)
                value_204 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_193, value_194, value_200, value_201, value_202, value_203)
            except (_Return, _Thrown) as _stmt_error:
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
                value_205 = local_t2p_l102_cfdbf1cea5_29
                _roots.operands[0].append(value_205)
                return value_205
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

def fn_t2p_rt_browser_program_ts_transports_174_0a42aca369(state, local_t2p_l112_d2555c70f0_0):
    "Generated function: fn_t2p_rt_browser_program_ts_transports_174_0a42aca369"
    with state._heap.frame(state, (local_t2p_l112_d2555c70f0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l113_2af19f2002_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l113_2af19f2002_2)
                    value_5 = value_4
                local_t2p_l114_c1b047f1d0_5 = value_5
                _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_browser_program_ts_channels_17354_b0c03ae8f2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l112_d2555c70f0_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l114_c1b047f1d0_5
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

_linked_fn_t2p_rt_browser_program_ts_jsBrowserAttac_7985584879 = False
def fn_t2p_rt_browser_program_ts_jsBrowserAttac_7985584879(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserAttac_7985584879"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserAttac_7985584879, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserAttac_7985584879:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserAttac_7985584879 = True
    with state._heap.frame(state, (local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l115_7d3eede67d_0.get()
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
                    value_9 = local_t2p_l115_7d3eede67d_0.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = fn_t2p_rt_browser_program_ts_transports_174_0a42aca369(state, value_10)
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
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_17)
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
                                value_19 = local_t2p_l116_1b5eaeac14_1.get()
                                value_20 = Type_t2p_rt_browser_program_ts_DocumentTransp_89263cce5e(value_19)
                                local_t2p_l117_eddef7ff3e_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l117_eddef7ff3e_20)
                            value_23 = value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_24], 1))
                        local_t2p_l118_0f6ac37989_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l118_0f6ac37989_25)
                    value_28 = value_27
                local_t2p_l119_ee62bc8e3f_28 = value_28
                _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = state.global_t2p_rt_browser_program_ts_channels_17354_b0c03ae8f2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l115_7d3eede67d_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l119_ee62bc8e3f_28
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

_linked_fn_t2p_rt_browser_program_ts_installDocumen_72686a760c = False
def fn_t2p_rt_browser_program_ts_installDocumen_72686a760c(state, local_t2p_l120_83e9545801_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_installDocumen_72686a760c"
    global _linked_fn_t2p_rt_browser_program_ts_installDocumen_72686a760c, unit_4d89f1d7a209, unit_557cc4ea44b0, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_program_ts_installDocumen_72686a760c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_program_ts_installDocumen_72686a760c = True
    with state._heap.frame(state, (local_t2p_l120_83e9545801_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l121_e79894b9e9_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l121_e79894b9e9_2)
                    value_5 = value_4
                local_t2p_l122_6062ad4e09_5 = value_5
                _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l120_83e9545801_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_program_ts_transports_174_0a42aca369(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l123_b768544202_9 = value_9
                _roots.scopes[-1].append(local_t2p_l123_b768544202_9)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l124_90f030d837_10 = _roots.bind(_Cell(0.0))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = state.global_t2p_rt_browser_program_ts_documentSocket_be9f2c42a1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l120_83e9545801_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l122_6062ad4e09_5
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
                local_t2p_l125_dfc203f750_15 = value_15
                _roots.scopes[-1].append(local_t2p_l125_dfc203f750_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l125_dfc203f750_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__b75b6b843b(state, capture0, _Cell(argument1))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__b75b6b843b, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__b75b6b843b), (state, capture0,))
                value_22 = _roots.keep(value_19(value_18))
                local_t2p_l126_a538c967b7_22 = value_22
                _roots.scopes[-1].append(local_t2p_l126_a538c967b7_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l120_83e9545801_0.get()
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
                value_30 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_27, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("WebSocket.prototype")
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    try:
                        value_33 = [_Cell(item) for item in ("protocol", "extensions", "binaryType", "bufferedAmount", "onopen", "onerror", "onclose", "onmessage",)]
                        value_34 = _Vector(value_33, 8)
                        local_t2p_l127_ca7e0756c7_34 = _roots.bind(_Cell(value_34))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l127_ca7e0756c7_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPartialHostObject_22032_7deaa2c3e4(state, value_31, value_32, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l128_3a025aedb1_39 = value_39
                _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__e93bc3d16e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_43()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__e93bc3d16e, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__e93bc3d16e), (state, ))
                value_44 = _roots.keep(value_43())
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l120_83e9545801_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l122_6062ad4e09_5
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _roots.keep(local_t2p_l124_90f030d837_10)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l125_dfc203f750_15
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                def value_54(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__b546f17e00(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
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
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__b546f17e00, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__b546f17e00), (state, capture0, capture1, capture2, capture3,))
                value_63 = _roots.keep(value_54(value_47, value_49, value_51, value_53))
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("function WebSocket() { [native code] }")
                _stmt_stack[-1].append(value_65)
                value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSourceHostFunction_8437_76287ef64f(state, value_41, value_42, value_45, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l129_56603719a4_66 = _roots.bind(_Cell(value_66))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l129_56603719a4_66.get()
                _stmt_stack[-1].append(value_68)
                value_69 = value_68.tag
                value_70 = value_69 != 7
                value_71 = value_70
                if not value_70:
                    value_72 = local_t2p_l128_3a025aedb1_39
                    value_73 = value_72.tag
                    value_74 = value_73 != 7
                    value_71 = value_74
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_75 = _Cell("t2p: missing WebSocket prototype")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_75)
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
                value_77 = local_t2p_l129_56603719a4_66.get()
                _stmt_stack[-1].append(value_77)
                if value_77.tag != 7:
                    raise PortableFault(1, None)
                value_78 = value_77._read(0)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("prototype")
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l128_3a025aedb1_39
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(False)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(False)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_79, value_80, value_82, value_83, value_84, value_85)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_87 = local_t2p_l128_3a025aedb1_39
                if value_87.tag != 7:
                    raise PortableFault(1, None)
                value_88 = value_87._read(0)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("constructor")
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l129_56603719a4_66.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(False)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(True)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(True)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_89, value_90, value_92, value_93, value_94, value_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_97 = [_Cell(item) for item in ("CONNECTING", "OPEN", "CLOSING", "CLOSED",)]
                        value_98 = _Vector(value_97, 4)
                        local_t2p_l130_57da4bd172_98 = _roots.bind(_Cell(value_98))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = _roots.keep(local_t2p_l130_57da4bd172_98)
                    value_101 = value_100
                local_t2p_l131_8161343142_101 = value_101
                _roots.scopes[-1].append(local_t2p_l131_8161343142_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l132_5f21fb8a24_102 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_104 = local_t2p_l132_5f21fb8a24_102
                            value_105 = local_t2p_l131_8161343142_101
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
                            _stmt_stack.append([])
                            try:
                                value_112 = local_t2p_l129_56603719a4_66.get()
                                _stmt_stack[-1].append(value_112)
                                if value_112.tag != 7:
                                    raise PortableFault(1, None)
                                value_113 = value_112._read(0)
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l131_8161343142_101
                                if value_115 is None:
                                    raise PortableFault(1, None)
                                value_116 = value_115.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l132_5f21fb8a24_102
                                value_118 = value_117
                                if math.isnan(value_118):
                                    value_118 = 0
                                elif math.isinf(value_118):
                                    value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                                else:
                                    value_118 = int(value_118)
                                value_119 = int(value_118) & ((1 << 64) - 1)
                                if value_119 < 0 or value_119 >= len(value_116.cells):
                                    raise PortableFault(1, None)
                                value_120 = value_116.cells[value_119].get()
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l132_5f21fb8a24_102
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(True)
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell(False)
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell(False)
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_114, value_121, value_125, value_126, value_127, value_128)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_130 = local_t2p_l128_3a025aedb1_39
                                if value_130.tag != 7:
                                    raise PortableFault(1, None)
                                value_131 = value_130._read(0)
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = local_t2p_l131_8161343142_101
                                if value_133 is None:
                                    raise PortableFault(1, None)
                                value_134 = value_133.get()
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l132_5f21fb8a24_102
                                value_136 = value_135
                                if math.isnan(value_136):
                                    value_136 = 0
                                elif math.isinf(value_136):
                                    value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                                else:
                                    value_136 = int(value_136)
                                value_137 = int(value_136) & ((1 << 64) - 1)
                                if value_137 < 0 or value_137 >= len(value_134.cells):
                                    raise PortableFault(1, None)
                                value_138 = value_134.cells[value_137].get()
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = local_t2p_l132_5f21fb8a24_102
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell(True)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell(False)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell(False)
                                _stmt_stack[-1].append(value_146)
                                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_132, value_139, value_143, value_144, value_145, value_146)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_148 = local_t2p_l132_5f21fb8a24_102
                                value_149 = value_148 + 1.0
                                local_t2p_l132_5f21fb8a24_102 = value_149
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
                value_150 = local_t2p_l128_3a025aedb1_39
                if value_150.tag != 7:
                    raise PortableFault(1, None)
                value_151 = value_150._read(0)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("readyState")
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("get readyState")
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(0.0)
                _stmt_stack[-1].append(value_155)
                value_156 = local_t2p_l126_a538c967b7_22
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                def value_158(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__72586c20cd(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_159 = capture0.get()
                        value_160 = value_159.clone() if value_159 is not None else None
                        value_161 = _Cell(value_160)
                        return value_158(value_161)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__72586c20cd, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__72586c20cd), (state, capture0,))
                value_162 = _roots.keep(value_158(value_157))
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_154, value_155, value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(True)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_152, value_153, value_165, value_167, value_168)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_170 = local_t2p_l128_3a025aedb1_39
                if value_170.tag != 7:
                    raise PortableFault(1, None)
                value_171 = value_170._read(0)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("send")
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("send")
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(1.0)
                _stmt_stack[-1].append(value_175)
                value_176 = local_t2p_l120_83e9545801_0.get()
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = local_t2p_l123_b768544202_9
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = local_t2p_l126_a538c967b7_22
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                def value_182(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__0829061422(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_183 = capture0.get()
                        value_184 = _Cell(value_183)
                        value_185 = capture1.get()
                        value_186 = _Cell(value_185)
                        value_187 = capture2.get()
                        value_188 = value_187.clone() if value_187 is not None else None
                        value_189 = _Cell(value_188)
                        return value_182(value_184, value_186, value_189)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__0829061422, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__0829061422), (state, capture0, capture1, capture2,))
                value_190 = _roots.keep(value_182(value_177, value_179, value_181))
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_174, value_175, value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(True)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(True)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(True)
                _stmt_stack[-1].append(value_196)
                value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_172, value_173, value_193, value_194, value_195, value_196)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_198 = local_t2p_l128_3a025aedb1_39
                if value_198.tag != 7:
                    raise PortableFault(1, None)
                value_199 = value_198._read(0)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell("close")
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell("close")
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(0.0)
                _stmt_stack[-1].append(value_203)
                value_204 = local_t2p_l126_a538c967b7_22
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                def value_206(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__d174de1489(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_207 = capture0.get()
                        value_208 = value_207.clone() if value_207 is not None else None
                        value_209 = _Cell(value_208)
                        return value_206(value_209)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__d174de1489, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__d174de1489), (state, capture0,))
                value_210 = _roots.keep(value_206(value_205))
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_202, value_203, value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(True)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(True)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(True)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_200, value_201, value_213, value_214, value_215, value_216)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l133_93c8fd8dd5_217 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l134_a802cd0be7_218 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_220 = local_t2p_l120_83e9545801_0.get()
                if value_220 is None:
                    raise PortableFault(1, None)
                value_221 = value_220.get()
                value_222 = (value_221._fields[0].get() if value_221._addressed & (1 << 0) else value_221._fields[0])
                if value_222 is None:
                    raise PortableFault(1, None)
                value_223 = value_222.get()
                value_224 = (value_223._fields[0].get() if value_223._addressed & (1 << 0) else value_223._fields[0])
                local_t2p_l135_096085a258_224 = value_224
                _roots.scopes[-1].append(local_t2p_l135_096085a258_224)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_226 = local_t2p_l135_096085a258_224
                value_227 = value_226.tag
                value_228 = value_227 == 7
                if value_228:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l136_ae846fa7aa_228 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_230 = local_t2p_l136_ae846fa7aa_228
                                    value_231 = local_t2p_l135_096085a258_224
                                    if value_231.tag != 7:
                                        raise PortableFault(1, None)
                                    value_232 = value_231._read(0)
                                    if value_232 is None:
                                        raise PortableFault(1, None)
                                    value_233 = value_232.get()
                                    value_234 = (value_233._fields[3].get() if value_233._addressed & (1 << 3) else value_233._fields[3])
                                    if value_234 is None:
                                        raise PortableFault(1, None)
                                    value_235 = value_234.get()
                                    value_236 = len(value_235.cells)
                                    value_237 = int(value_236) & ((1 << 64) - 1)
                                    value_238 = float(value_237)
                                    value_239 = value_230 < value_238
                                    value_240 = value_239
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_240:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_241 = local_t2p_l135_096085a258_224
                                            if value_241.tag != 7:
                                                raise PortableFault(1, None)
                                            value_242 = value_241._read(0)
                                            if value_242 is None:
                                                raise PortableFault(1, None)
                                            value_243 = value_242.get()
                                            value_244 = (value_243._fields[3].get() if value_243._addressed & (1 << 3) else value_243._fields[3])
                                            if value_244 is None:
                                                raise PortableFault(1, None)
                                            value_245 = value_244.get()
                                            value_246 = local_t2p_l136_ae846fa7aa_228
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
                                            local_t2p_l137_81d478ef98_249 = _roots.bind(_Cell(value_249))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_251 = local_t2p_l137_81d478ef98_249.get()
                                            _stmt_stack[-1].append(value_251)
                                            if value_251 is None:
                                                raise PortableFault(1, None)
                                            value_252 = value_251.get()
                                            _stmt_stack[-1].append(value_252)
                                            value_253 = (value_252._fields[0].get() if value_252._addressed & (1 << 0) else value_252._fields[0])
                                            _stmt_stack[-1].append(value_253)
                                            value_254 = value_253.tag
                                            value_255 = value_254 == 4
                                            value_256 = value_255
                                            if value_255:
                                                value_257 = local_t2p_l137_81d478ef98_249.get()
                                                _stmt_stack[-1].append(value_257)
                                                if value_257 is None:
                                                    raise PortableFault(1, None)
                                                value_258 = value_257.get()
                                                _stmt_stack[-1].append(value_258)
                                                value_259 = (value_258._fields[0].get() if value_258._addressed & (1 << 0) else value_258._fields[0])
                                                _stmt_stack[-1].append(value_259)
                                                if value_259.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_260 = value_259._read(0)
                                                value_261 = value_260 == "fetch"
                                                value_256 = value_261
                                            value_262 = value_256
                                            if value_256:
                                                value_263 = local_t2p_l137_81d478ef98_249.get()
                                                _stmt_stack[-1].append(value_263)
                                                if value_263 is None:
                                                    raise PortableFault(1, None)
                                                value_264 = value_263.get()
                                                _stmt_stack[-1].append(value_264)
                                                value_265 = (value_264._fields[4].get() if value_264._addressed & (1 << 4) else value_264._fields[4])
                                                value_266 = not (value_265)
                                                value_262 = value_266
                                            value_267 = value_262
                                            if value_262:
                                                value_268 = local_t2p_l137_81d478ef98_249.get()
                                                _stmt_stack[-1].append(value_268)
                                                if value_268 is None:
                                                    raise PortableFault(1, None)
                                                value_269 = value_268.get()
                                                _stmt_stack[-1].append(value_269)
                                                value_270 = (value_269._fields[8].get() if value_269._addressed & (1 << 8) else value_269._fields[8])
                                                value_271 = value_270 != ""
                                                value_267 = value_271
                                            if value_267:
                                                def value_272():
                                                    nonlocal local_t2p_l133_93c8fd8dd5_217, local_t2p_l134_a802cd0be7_218, local_t2p_l136_ae846fa7aa_228
                                                    with _roots.heap.statement_context:
                                                        value_273 = None
                                                        try:
                                                            value_275 = local_t2p_l137_81d478ef98_249.get()
                                                            _stmt_stack[-1].append(value_275)
                                                            if value_275 is None:
                                                                raise PortableFault(1, None)
                                                            value_276 = value_275.get()
                                                            _stmt_stack[-1].append(value_276)
                                                            value_274 = value_276
                                                        except PortableFault as value_277:
                                                            value_273 = value_277
                                                            value_274 = None
                                                        value_278 = _Cell("fetch")
                                                        _stmt_stack[-1].append(value_278)
                                                        value_279 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = _Cell("function fetch() { [native code] }")
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = _Cell(False)
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = _Cell(True)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = local_t2p_l120_83e9545801_0.get()
                                                        _stmt_stack[-1].append(value_283)
                                                        value_284 = _Cell(value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        def value_285(capture0):
                                                            def invoke(argument1, argument2, argument3, argument4):
                                                                return fn_t2p_rt_browser_program_ts_t2p_static_fn__9880b04eaf(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                            def clone():
                                                                value_286 = capture0.get()
                                                                value_287 = _Cell(value_286)
                                                                return value_285(value_287)
                                                            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__9880b04eaf, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__9880b04eaf), (state, capture0,))
                                                        value_288 = _roots.keep(value_285(value_284))
                                                        value_289 = _Cell(value_288)
                                                        _stmt_stack[-1].append(value_289)
                                                        value_290 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_278, value_279, value_280, value_281, value_282, value_289)
                                                        _stmt_stack[-1].append(value_290)
                                                        if value_273 is not None:
                                                            raise value_273
                                                        value_274._cell(1).value = value_290
                                                    try:
                                                        value_291 = None
                                                        try:
                                                            value_293 = local_t2p_l137_81d478ef98_249.get()
                                                            if value_293 is None:
                                                                raise PortableFault(1, None)
                                                            value_294 = value_293.get()
                                                            value_292 = value_294
                                                        except PortableFault as value_295:
                                                            value_291 = value_295
                                                            value_292 = None
                                                        if value_291 is not None:
                                                            raise value_291
                                                        value_292._cell(8).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l134_a802cd0be7_218 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_272()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_296 = local_t2p_l137_81d478ef98_249.get()
                                            _stmt_stack[-1].append(value_296)
                                            if value_296 is None:
                                                raise PortableFault(1, None)
                                            value_297 = value_296.get()
                                            _stmt_stack[-1].append(value_297)
                                            value_298 = (value_297._fields[0].get() if value_297._addressed & (1 << 0) else value_297._fields[0])
                                            _stmt_stack[-1].append(value_298)
                                            value_299 = value_298.tag
                                            value_300 = value_299 == 4
                                            value_301 = value_300
                                            if value_300:
                                                value_302 = local_t2p_l137_81d478ef98_249.get()
                                                _stmt_stack[-1].append(value_302)
                                                if value_302 is None:
                                                    raise PortableFault(1, None)
                                                value_303 = value_302.get()
                                                _stmt_stack[-1].append(value_303)
                                                value_304 = (value_303._fields[0].get() if value_303._addressed & (1 << 0) else value_303._fields[0])
                                                _stmt_stack[-1].append(value_304)
                                                if value_304.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_305 = value_304._read(0)
                                                value_306 = value_305 == "WebSocket"
                                                value_301 = value_306
                                            value_307 = value_301
                                            if value_301:
                                                value_308 = local_t2p_l137_81d478ef98_249.get()
                                                _stmt_stack[-1].append(value_308)
                                                if value_308 is None:
                                                    raise PortableFault(1, None)
                                                value_309 = value_308.get()
                                                _stmt_stack[-1].append(value_309)
                                                value_310 = (value_309._fields[4].get() if value_309._addressed & (1 << 4) else value_309._fields[4])
                                                value_311 = not (value_310)
                                                value_307 = value_311
                                            value_312 = value_307
                                            if value_307:
                                                value_313 = local_t2p_l137_81d478ef98_249.get()
                                                _stmt_stack[-1].append(value_313)
                                                if value_313 is None:
                                                    raise PortableFault(1, None)
                                                value_314 = value_313.get()
                                                _stmt_stack[-1].append(value_314)
                                                value_315 = (value_314._fields[8].get() if value_314._addressed & (1 << 8) else value_314._fields[8])
                                                value_316 = value_315 != ""
                                                value_312 = value_316
                                            if value_312:
                                                def value_317():
                                                    nonlocal local_t2p_l133_93c8fd8dd5_217, local_t2p_l134_a802cd0be7_218, local_t2p_l136_ae846fa7aa_228
                                                    try:
                                                        value_318 = None
                                                        try:
                                                            value_320 = local_t2p_l137_81d478ef98_249.get()
                                                            if value_320 is None:
                                                                raise PortableFault(1, None)
                                                            value_321 = value_320.get()
                                                            value_319 = value_321
                                                        except PortableFault as value_322:
                                                            value_318 = value_322
                                                            value_319 = None
                                                        value_323 = local_t2p_l129_56603719a4_66.get()
                                                        if value_318 is not None:
                                                            raise value_318
                                                        value_319._cell(1).value = value_323
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_324 = None
                                                        try:
                                                            value_326 = local_t2p_l137_81d478ef98_249.get()
                                                            if value_326 is None:
                                                                raise PortableFault(1, None)
                                                            value_327 = value_326.get()
                                                            value_325 = value_327
                                                        except PortableFault as value_328:
                                                            value_324 = value_328
                                                            value_325 = None
                                                        if value_324 is not None:
                                                            raise value_324
                                                        value_325._cell(8).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l133_93c8fd8dd5_217 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_317()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_329 = local_t2p_l136_ae846fa7aa_228
                                        value_330 = value_329 + 1.0
                                        local_t2p_l136_ae846fa7aa_228 = value_330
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
                value_331 = local_t2p_l134_a802cd0be7_218
                value_332 = not (value_331)
                value_333 = value_332
                if not value_332:
                    value_334 = local_t2p_l133_93c8fd8dd5_217
                    value_335 = not (value_334)
                    value_333 = value_335
                if value_333:
                    _stmt_stack.append([])
                    try:
                        value_336 = _Cell("t2p: expected unbound browser transport descriptors")
                        _stmt_stack[-1].append(value_336)
                        value_337 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_336)
                        _stmt_stack[-1].append(value_337)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_program_ts_documentSocket_50c7b3ccd2 = False
def fn_t2p_rt_browser_program_ts_documentSocket_50c7b3ccd2(state, local_t2p_l138_ca7e7b6362_0) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_documentSocket_50c7b3ccd2"
    global _linked_fn_t2p_rt_browser_program_ts_documentSocket_50c7b3ccd2, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_program_ts_documentSocket_50c7b3ccd2:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_program_ts_documentSocket_50c7b3ccd2 = True
    with state._heap.frame(state, (local_t2p_l138_ca7e7b6362_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l139_5521bc3a57_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l139_5521bc3a57_2)
                    value_5 = value_4
                local_t2p_l140_e536a2cffc_5 = value_5
                _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_browser_program_ts_documentSocket_be9f2c42a1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l138_ca7e7b6362_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l140_e536a2cffc_5
                if not isinstance(value_7, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                value_10 = _roots.keep(value_7.entries.get(id(value_8)))
                if value_10 is None:
                    value_11 = value_9
                else:
                    value_11 = value_10[1]
                value_12 = _roots.keep(value_11)
                local_t2p_l141_870182163f_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l141_870182163f_12.get()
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
                    value_21 = local_t2p_l138_ca7e7b6362_0.get()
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
                value_26 = local_t2p_l138_ca7e7b6362_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_t2p_rt_browser_program_ts_transports_174_0a42aca369(state, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l142_7614050236_28 = _roots.bind(_Cell(value_28))
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l141_870182163f_12.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = len(value_31.cells)
                value_33 = int(value_32) & ((1 << 64) - 1)
                value_34 = float(value_33)
                local_t2p_l143_6d81c35155_34 = value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l144_afba9a0f90_35 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_37 = local_t2p_l144_afba9a0f90_35
                            value_38 = local_t2p_l143_6d81c35155_34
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
                                    value_41 = local_t2p_l141_870182163f_12.get()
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
                                    local_t2p_l145_0cd52f4c23_45 = _roots.bind(_Cell(value_45))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l146_e0c98ecf34_46 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_48 = local_t2p_l146_e0c98ecf34_46
                                                value_49 = local_t2p_l141_870182163f_12.get()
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
                                                    nonlocal local_t2p_l143_6d81c35155_34, local_t2p_l144_afba9a0f90_35, local_t2p_l146_e0c98ecf34_46
                                                    try:
                                                        value_57 = None
                                                        try:
                                                            value_59 = local_t2p_l141_870182163f_12.get()
                                                            if value_59 is None:
                                                                raise PortableFault(1, None)
                                                            value_60 = value_59.get()
                                                            value_58 = value_60
                                                        except PortableFault as value_61:
                                                            value_57 = value_61
                                                            value_58 = None
                                                        value_62 = local_t2p_l146_e0c98ecf34_46
                                                        value_63 = value_62 - 1.0
                                                        value_64 = value_63
                                                        if math.isnan(value_64):
                                                            value_64 = 0
                                                        elif math.isinf(value_64):
                                                            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                                        else:
                                                            value_64 = int(value_64)
                                                        value_65 = int(value_64) & ((1 << 64) - 1)
                                                        value_66 = local_t2p_l141_870182163f_12.get()
                                                        if value_66 is None:
                                                            raise PortableFault(1, None)
                                                        value_67 = value_66.get()
                                                        value_68 = local_t2p_l146_e0c98ecf34_46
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
                                                    nonlocal local_t2p_l143_6d81c35155_34, local_t2p_l144_afba9a0f90_35, local_t2p_l146_e0c98ecf34_46
                                                    try:
                                                        value_73 = local_t2p_l146_e0c98ecf34_46
                                                        value_74 = value_73 + 1.0
                                                        local_t2p_l146_e0c98ecf34_46 = value_74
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
                                    value_75 = local_t2p_l141_870182163f_12.get()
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
                                            nonlocal local_t2p_l143_6d81c35155_34, local_t2p_l144_afba9a0f90_35
                                            _stmt_stack.append([])
                                            try:
                                                value_81 = local_t2p_l141_870182163f_12.get()
                                                _stmt_stack[-1].append(value_81)
                                                value_82 = local_t2p_l141_870182163f_12.get()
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
                                    local_t2p_l147_f90dc91665_89 = _roots.bind(_Cell("error"))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l148_6d4368a803_90 = _roots.bind(_Cell(""))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_92 = local_t2p_l142_7614050236_28.get()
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
                                            nonlocal local_t2p_l143_6d81c35155_34, local_t2p_l144_afba9a0f90_35
                                            with _roots.heap.statement_context:
                                                value_99 = local_t2p_l145_0cd52f4c23_45.get()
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
                                                            value_103 = local_t2p_l142_7614050236_28.get()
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
                                                            value_110 = local_t2p_l145_0cd52f4c23_45.get()
                                                            _stmt_stack[-1].append(value_110)
                                                            if value_110 is None:
                                                                raise PortableFault(1, None)
                                                            value_111 = value_110.get()
                                                            _stmt_stack[-1].append(value_111)
                                                            value_112 = (value_111._fields[2].get() if value_111._addressed & (1 << 2) else value_111._fields[2])
                                                            value_113 = local_t2p_l145_0cd52f4c23_45.get()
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
                                                            local_t2p_l149_a3697c3e83_116 = value_116
                                                            _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_116)
                                                        with _roots.heap.statement_context:
                                                            value_118 = local_t2p_l149_a3697c3e83_116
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
                                                                        value_124 = local_t2p_l145_0cd52f4c23_45.get()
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
                                                                        value_129 = local_t2p_l145_0cd52f4c23_45.get()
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
                                                                    local_t2p_l147_f90dc91665_89.value = "open"
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_132 = local_t2p_l145_0cd52f4c23_45.get()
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
                                                                    value_136 = local_t2p_l142_7614050236_28.get()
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
                                                                    value_143 = local_t2p_l145_0cd52f4c23_45.get()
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
                                                                    local_t2p_l150_e87f8ce08f_146 = value_146
                                                                    _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_146)
                                                                with _roots.heap.statement_context:
                                                                    value_148 = local_t2p_l150_e87f8ce08f_146
                                                                    if value_148 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_149 = value_148.get()
                                                                    _stmt_stack[-1].append(value_149)
                                                                    value_150 = (value_149._fields[0].get() if value_149._addressed & (1 << 0) else value_149._fields[0])
                                                                    value_151 = value_150 == 0.0
                                                                    if value_151:
                                                                        with _roots.heap.statement_context:
                                                                            value_152 = local_t2p_l141_870182163f_12.get()
                                                                            _stmt_stack[-1].append(value_152)
                                                                            if value_152 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_153 = value_152.get()
                                                                            _stmt_stack[-1].append(value_153)
                                                                            value_154 = local_t2p_l145_0cd52f4c23_45.get()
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
                                                                    value_157 = local_t2p_l150_e87f8ce08f_146
                                                                    if value_157 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_158 = value_157.get()
                                                                    _stmt_stack[-1].append(value_158)
                                                                    value_159 = (value_158._fields[0].get() if value_158._addressed & (1 << 0) else value_158._fields[0])
                                                                    value_160 = value_159 == 1.0
                                                                    if value_160:
                                                                        try:
                                                                            local_t2p_l147_f90dc91665_89.value = "message"
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            value_161 = local_t2p_l150_e87f8ce08f_146
                                                                            if value_161 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_162 = value_161.get()
                                                                            value_163 = (value_162._fields[1].get() if value_162._addressed & (1 << 1) else value_162._fields[1])
                                                                            local_t2p_l148_6d4368a803_90.value = value_163
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_164 = local_t2p_l150_e87f8ce08f_146
                                                                    if value_164 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_165 = value_164.get()
                                                                    _stmt_stack[-1].append(value_165)
                                                                    value_166 = (value_165._fields[0].get() if value_165._addressed & (1 << 0) else value_165._fields[0])
                                                                    value_167 = value_166 == 3.0
                                                                    if value_167:
                                                                        try:
                                                                            local_t2p_l147_f90dc91665_89.value = "close"
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_168 = local_t2p_l145_0cd52f4c23_45.get()
                                                                _stmt_stack[-1].append(value_168)
                                                                if value_168 is None:
                                                                    raise PortableFault(1, None)
                                                                value_169 = value_168.get()
                                                                _stmt_stack[-1].append(value_169)
                                                                value_170 = (value_169._fields[5].get() if value_169._addressed & (1 << 5) else value_169._fields[5])
                                                                if value_170:
                                                                    with _roots.heap.statement_context:
                                                                        value_171 = local_t2p_l142_7614050236_28.get()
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
                                                                        value_178 = local_t2p_l145_0cd52f4c23_45.get()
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
                                                                        local_t2p_l147_f90dc91665_89.value = "close"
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
                                    value_182 = local_t2p_l138_ca7e7b6362_0.get()
                                    _stmt_stack[-1].append(value_182)
                                    if value_182 is None:
                                        raise PortableFault(1, None)
                                    value_183 = value_182.get()
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = (value_183._fields[3].get() if value_183._addressed & (1 << 3) else value_183._fields[3])
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = local_t2p_l145_0cd52f4c23_45.get()
                                    _stmt_stack[-1].append(value_186)
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_185, value_189)
                                    _stmt_stack[-1].append(value_190)
                                    local_t2p_l151_9fc4f6207a_190 = value_190
                                    _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_190)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_192 = local_t2p_l147_f90dc91665_89.get()
                                    value_193 = value_192 == "open"
                                    value_194 = value_193
                                    if not value_193:
                                        value_195 = local_t2p_l147_f90dc91665_89.get()
                                        value_196 = value_195 == "message"
                                        value_194 = value_196
                                    if value_194:
                                        def value_197():
                                            nonlocal local_t2p_l143_6d81c35155_34, local_t2p_l144_afba9a0f90_35
                                            with _roots.heap.statement_context:
                                                value_198 = local_t2p_l141_870182163f_12.get()
                                                _stmt_stack[-1].append(value_198)
                                                if value_198 is None:
                                                    raise PortableFault(1, None)
                                                value_199 = value_198.get()
                                                _stmt_stack[-1].append(value_199)
                                                value_200 = local_t2p_l145_0cd52f4c23_45.get()
                                                _stmt_stack[-1].append(value_200)
                                                value_201 = value_199.capacity
                                                try:
                                                    value_199.cells.append(_Cell(value_200))
                                                    value_202 = len(value_199.cells)
                                                    value_199.capacity = value_201 if value_202 <= value_201 else max(value_202, max(1, value_201 * 2))
                                                    if value_199.capacity != value_201:
                                                        value_199.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_197()
                                    else:
                                        def value_203():
                                            nonlocal local_t2p_l143_6d81c35155_34, local_t2p_l144_afba9a0f90_35
                                            try:
                                                value_204 = None
                                                try:
                                                    value_206 = local_t2p_l145_0cd52f4c23_45.get()
                                                    if value_206 is None:
                                                        raise PortableFault(1, None)
                                                    value_207 = value_206.get()
                                                    value_205 = value_207
                                                except PortableFault as value_208:
                                                    value_204 = value_208
                                                    value_205 = None
                                                if value_204 is not None:
                                                    raise value_204
                                                value_205._cell(1).value = 3.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_203()
                                _stmt_stack.append([])
                                try:
                                    value_209 = local_t2p_l138_ca7e7b6362_0.get()
                                    _stmt_stack[-1].append(value_209)
                                    if value_209 is None:
                                        raise PortableFault(1, None)
                                    value_210 = value_209.get()
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = (value_210._fields[3].get() if value_210._addressed & (1 << 3) else value_210._fields[3])
                                    _stmt_stack[-1].append(value_211)
                                    if value_211 is None:
                                        raise PortableFault(1, None)
                                    value_212 = value_211.get()
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = (value_212._fields[6].get() if value_212._addressed & (1 << 6) else value_212._fields[6])
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = local_t2p_l138_ca7e7b6362_0.get()
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell(value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = local_t2p_l145_0cd52f4c23_45.get()
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _roots.keep(local_t2p_l147_f90dc91665_89)
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _roots.keep(local_t2p_l148_6d4368a803_90)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = local_t2p_l151_9fc4f6207a_190
                                    value_223 = _Cell(value_222)
                                    _stmt_stack[-1].append(value_223)
                                    def value_224(capture0, capture1, capture2, capture3, capture4):
                                        def invoke():
                                            return fn_t2p_rt_browser_program_ts_t2p_static_fn__e5f1049c94(state, capture0, capture1, capture2, capture3, capture4)
                                        def clone():
                                            value_225 = capture0.get()
                                            value_226 = _Cell(value_225)
                                            value_227 = capture1.get()
                                            value_228 = _Cell(value_227)
                                            value_229 = capture2.get()
                                            value_230 = _Cell(value_229)
                                            value_231 = capture3.get()
                                            value_232 = _Cell(value_231)
                                            value_233 = capture4.get()
                                            value_234 = _Cell(value_233)
                                            return value_224(value_226, value_228, value_230, value_232, value_234)
                                        return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__e5f1049c94, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__e5f1049c94), (state, capture0, capture1, capture2, capture3, capture4,))
                                    value_235 = _roots.keep(value_224(value_215, value_217, value_219, value_221, value_223))
                                    if value_213 is None:
                                        raise PortableFault(1, None)
                                    value_236 = value_213.invoke(value_235)
                                    _stmt_stack[-1].append(value_236)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_237 = local_t2p_l144_afba9a0f90_35
                                value_238 = value_237 + 1.0
                                local_t2p_l144_afba9a0f90_35 = value_238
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

_linked_fn_t2p_rt_browser_program_ts_documentPost_2_c5ae53980b = False
def fn_t2p_rt_browser_program_ts_documentPost_2_c5ae53980b(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2):
    "Generated function: fn_t2p_rt_browser_program_ts_documentPost_2_c5ae53980b"
    global _linked_fn_t2p_rt_browser_program_ts_documentPost_2_c5ae53980b, unit_276a81d31fb4, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_program_ts_documentPost_2_c5ae53980b:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_program_ts_documentPost_2_c5ae53980b = True
    with state._heap.frame(state, (local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l152_3241db987f_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("location")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l155_a896252f35_9 = value_9
                _roots.scopes[-1].append(local_t2p_l155_a896252f35_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l153_32630c5be0_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l155_a896252f35_9
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("href")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_17)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_browser_program_ts_resolveEndpoin_96b886a30d(state, value_12, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l156_cfe87aebb9_21 = value_21
                _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l156_cfe87aebb9_21
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[11].get() if value_24._addressed & (1 << 11) else value_24._fields[11])
                value_26 = local_t2p_l155_a896252f35_9
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("origin")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_30)
                value_32 = value_25 != value_31
                value_33 = value_32
                if not value_32:
                    value_34 = local_t2p_l156_cfe87aebb9_21
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = (value_35._fields[6].get() if value_35._addressed & (1 << 6) else value_35._fields[6])
                    value_37 = value_36 != ""
                    value_33 = value_37
                value_38 = value_33
                if not value_33:
                    value_39 = local_t2p_l156_cfe87aebb9_21
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = (value_40._fields[7].get() if value_40._addressed & (1 << 7) else value_40._fields[7])
                    value_42 = value_41 != ""
                    value_38 = value_42
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_43 = _Cell("t2p: browser fetch outside the selected asset origin needs a real transport")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_43)
                        _stmt_stack[-1].append(value_44)
                        _roots.operands[0].append(value_44)
                        return value_44
                    except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l154_d6377fcd0c_2.get()
                _stmt_stack[-1].append(value_45)
                value_46 = value_45.tag
                value_47 = value_46 != 7
                value_48 = value_47
                if not value_47:
                    value_49 = local_t2p_l154_d6377fcd0c_2.get()
                    _stmt_stack[-1].append(value_49)
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = _Cell("method")
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_53)
                    value_55 = value_54 != "POST"
                    value_48 = value_55
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_56 = _Cell("t2p: document channel only admits POST requests")
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_56)
                        _stmt_stack[-1].append(value_57)
                        _roots.operands[0].append(value_57)
                        return value_57
                    except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l154_d6377fcd0c_2.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("signal")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l157_50fb04dc1b_61 = value_61
                _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l157_50fb04dc1b_61
                value_64 = value_63.tag
                value_65 = value_64 != 0
                value_66 = value_65
                if value_65:
                    value_67 = local_t2p_l157_50fb04dc1b_61
                    value_68 = value_67.tag
                    value_69 = value_68 != 1
                    value_66 = value_69
                if value_66:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l152_3241db987f_0.get()
                        _stmt_stack[-1].append(value_70)
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = (value_71._fields[3].get() if value_71._addressed & (1 << 3) else value_71._fields[3])
                        _stmt_stack[-1].append(value_72)
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = (value_73._fields[7].get() if value_73._addressed & (1 << 7) else value_73._fields[7])
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l157_50fb04dc1b_61
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_76 = value_74.invoke(value_75, "Failed to execute 'fetch' on 'Window': ")
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_77 = _Vector([], 0)
                        local_t2p_l158_d72a5b5a82_77 = _roots.bind(_Cell(value_77))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = _roots.keep(local_t2p_l158_d72a5b5a82_77)
                    value_80 = value_79
                local_t2p_l159_6525af1b89_80 = value_80
                _roots.scopes[-1].append(local_t2p_l159_6525af1b89_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = state.global_t2p_rt_browser_program_ts_documentReques_60f22e4fcd.get()
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l152_3241db987f_0.get()
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l159_6525af1b89_80
                if not isinstance(value_82, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_82.check(state._heap, value_83, 1, "t2p: invalid weak-table handle")
                value_85 = _roots.keep(value_82.entries.get(id(value_83)))
                if value_85 is None:
                    value_86 = value_84
                else:
                    value_86 = value_85[1]
                value_87 = _roots.keep(value_86)
                local_t2p_l160_dba3228c45_87 = value_87
                _roots.scopes[-1].append(local_t2p_l160_dba3228c45_87)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_89)
                local_t2p_l161_56399994a4_89 = value_89
                _roots.scopes[-1].append(local_t2p_l161_56399994a4_89)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_91 = local_t2p_l154_d6377fcd0c_2.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("body")
                _stmt_stack[-1].append(value_93)
                value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                _stmt_stack[-1].append(value_94)
                local_t2p_l162_8080691cd2_94 = value_94
                _roots.scopes[-1].append(local_t2p_l162_8080691cd2_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_96 = local_t2p_l162_8080691cd2_94
                value_97 = value_96.tag
                value_98 = value_97 != 4
                value_99 = value_98
                if not value_98:
                    value_100 = local_t2p_l156_cfe87aebb9_21
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100.get()
                    _stmt_stack[-1].append(value_101)
                    value_102 = (value_101._fields[9].get() if value_101._addressed & (1 << 9) else value_101._fields[9])
                    value_103 = value_102 != ""
                    value_99 = value_103
                value_104 = value_99
                if not value_99:
                    value_105 = local_t2p_l156_cfe87aebb9_21
                    if value_105 is None:
                        raise PortableFault(1, None)
                    value_106 = value_105.get()
                    _stmt_stack[-1].append(value_106)
                    value_107 = (value_106._fields[10].get() if value_106._addressed & (1 << 10) else value_106._fields[10])
                    value_108 = value_107 != ""
                    value_104 = value_108
                if value_104:
                    _stmt_stack.append([])
                    try:
                        value_109 = _Cell("t2p: document RPC requires a plain path and a text payload")
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_109)
                        _stmt_stack[-1].append(value_110)
                        _roots.operands[0].append(value_110)
                        return value_110
                    except (_Return, _Thrown) as _stmt_error:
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
                value_111 = local_t2p_l160_dba3228c45_87
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _stmt_stack[-1].append(value_112)
                with _roots.heap.scope_context:
                    try:
                        value_113 = local_t2p_l161_56399994a4_89
                        value_114 = local_t2p_l157_50fb04dc1b_61
                        value_115 = local_t2p_l156_cfe87aebb9_21
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115.get()
                        value_117 = (value_116._fields[8].get() if value_116._addressed & (1 << 8) else value_116._fields[8])
                        value_118 = local_t2p_l162_8080691cd2_94
                        if value_118.tag != 4:
                            raise PortableFault(1, None)
                        value_119 = value_118._read(0)
                        value_120 = Type_t2p_rt_browser_program_ts_DocumentReques_720aac9970(value_113, value_114, value_117, value_119)
                        local_t2p_l163_2b47db7f96_120 = _roots.bind(_Cell(value_120))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = _roots.keep(local_t2p_l163_2b47db7f96_120)
                    value_123 = value_122
                value_124 = value_112.capacity
                try:
                    value_112.cells.append(_Cell(value_123))
                    value_125 = len(value_112.cells)
                    value_112.capacity = value_124 if value_125 <= value_124 else max(value_125, max(1, value_124 * 2))
                    if value_112.capacity != value_124:
                        value_112.owner = object()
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
                value_126 = state.global_t2p_rt_browser_program_ts_documentReques_60f22e4fcd.get()
                _stmt_stack[-1].append(value_126)
                value_127 = local_t2p_l152_3241db987f_0.get()
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l160_dba3228c45_87
                if not isinstance(value_126, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_126.check(state._heap, value_127, 1, "t2p: invalid weak-table handle")
                value_126.set_entry(value_127, value_128)
            except (_Return, _Thrown) as _stmt_error:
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
                value_129 = local_t2p_l161_56399994a4_89
                if value_129 is None:
                    raise PortableFault(1, None)
                value_130 = value_129.get()
                value_131 = (value_130._fields[0].get() if value_130._addressed & (1 << 0) else value_130._fields[0])
                _roots.operands[0].append(value_131)
                return value_131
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

def fn_t2p_rt_browser_program_ts_documentRespon_51c0ad643e(state, local_t2p_l164_eedf7b2887_0) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_documentRespon_51c0ad643e"
    with state._heap.frame(state, (local_t2p_l164_eedf7b2887_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l165_e9f40e69ab_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l165_e9f40e69ab_2)
                    value_5 = value_4
                local_t2p_l166_17780fbaaa_5 = value_5
                _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_browser_program_ts_documentReques_60f22e4fcd.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l164_eedf7b2887_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l166_17780fbaaa_5
                if not isinstance(value_7, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                value_10 = _roots.keep(value_7.entries.get(id(value_8)))
                if value_10 is None:
                    value_11 = value_9
                else:
                    value_11 = value_10[1]
                value_12 = _roots.keep(value_11)
                local_t2p_l167_539316a31d_12 = value_12
                _roots.scopes[-1].append(local_t2p_l167_539316a31d_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l164_eedf7b2887_0.get()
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
                    value_20 = local_t2p_l167_539316a31d_12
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
                value_26 = local_t2p_l167_539316a31d_12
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
                local_t2p_l168_b0cb593167_30 = value_30
                _roots.scopes[-1].append(local_t2p_l168_b0cb593167_30)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l169_cfb1510321_31 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_33 = local_t2p_l169_cfb1510321_31
                            value_34 = local_t2p_l167_539316a31d_12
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
                                    value_43 = local_t2p_l167_539316a31d_12
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    value_42 = value_44
                                except PortableFault as value_45:
                                    value_41 = value_45
                                    value_42 = None
                                value_46 = local_t2p_l169_cfb1510321_31
                                value_47 = value_46 - 1.0
                                value_48 = value_47
                                if math.isnan(value_48):
                                    value_48 = 0
                                elif math.isinf(value_48):
                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                else:
                                    value_48 = int(value_48)
                                value_49 = int(value_48) & ((1 << 64) - 1)
                                value_50 = local_t2p_l167_539316a31d_12
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                value_52 = local_t2p_l169_cfb1510321_31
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
                                value_56 = local_t2p_l169_cfb1510321_31
                                value_57 = value_56 + 1.0
                                local_t2p_l169_cfb1510321_31 = value_57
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
                value_58 = local_t2p_l167_539316a31d_12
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
                        value_63 = local_t2p_l167_539316a31d_12
                        value_64 = local_t2p_l167_539316a31d_12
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
                value_72 = local_t2p_l164_eedf7b2887_0.get()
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
                value_77 = local_t2p_l164_eedf7b2887_0.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l168_b0cb593167_30
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                def value_81(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__3f6211050c(state, capture0, capture1)
                    def clone():
                        value_82 = capture0.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture1.get()
                        value_85 = _Cell(value_84)
                        return value_81(value_83, value_85)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__3f6211050c, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__3f6211050c), (state, capture0, capture1,))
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

def fn_t2p_rt_browser_program_ts_t2p_static_fn__788dde63fe(state) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__788dde63fe"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__fcdc5a8df5 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__fcdc5a8df5(state, local_t2p_l170_ee05324780_0):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__fcdc5a8df5"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__fcdc5a8df5, unit_5f1acd6a945c, unit_978244ecfe9e, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__fcdc5a8df5:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__fcdc5a8df5 = True
    with state._heap.frame(state, (local_t2p_l170_ee05324780_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l170_ee05324780_0.get()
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
                value_5 = local_t2p_l170_ee05324780_0.get()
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__92392f447d = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__92392f447d(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3, local_t2p_l175_9a4619eb6b_4, local_t2p_l176_e12fe5541c_5) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__92392f447d"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__92392f447d, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_ac73ed8aef22, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__92392f447d:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__92392f447d = True
    with state._heap.frame(state, (local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3, local_t2p_l175_9a4619eb6b_4, local_t2p_l176_e12fe5541c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l172_329f1406cf_1.get()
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
                    value_14 = local_t2p_l171_a234491217_0.get()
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
                    value_19 = local_t2p_l174_40543aba3e_3.get()
                    local_t2p_l177_6943ff4e80_19 = value_19
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l177_6943ff4e80_19
                            value_22 = local_t2p_l173_06567c6827_2.get()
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
                                    value_31 = local_t2p_l173_06567c6827_2.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l177_6943ff4e80_19
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_32, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    local_t2p_l178_3fae759af4_35 = value_35
                                    _roots.scopes[-1].append(local_t2p_l178_3fae759af4_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l178_3fae759af4_35
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                                    value_40 = value_39 != "script"
                                    value_41 = value_40
                                    if not value_40:
                                        value_42 = local_t2p_l178_3fae759af4_35
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                                        value_45 = value_44 != "http://www.w3.org/1999/xhtml"
                                        value_41 = value_45
                                    if value_41:
                                        def value_46():
                                            nonlocal local_t2p_l177_6943ff4e80_19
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
                                    local_t2p_l179_3f91bb9e57_46 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l180_1b5db7117d_47 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_49 = local_t2p_l180_1b5db7117d_47
                                                value_50 = local_t2p_l175_9a4619eb6b_4.get()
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
                                                    nonlocal local_t2p_l177_6943ff4e80_19, local_t2p_l179_3f91bb9e57_46, local_t2p_l180_1b5db7117d_47
                                                    with _roots.heap.statement_context:
                                                        value_58 = local_t2p_l175_9a4619eb6b_4.get()
                                                        _stmt_stack[-1].append(value_58)
                                                        if value_58 is None:
                                                            raise PortableFault(1, None)
                                                        value_59 = value_58.get()
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = local_t2p_l180_1b5db7117d_47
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
                                                        value_64 = local_t2p_l177_6943ff4e80_19
                                                        value_65 = value_63 == value_64
                                                        if value_65:
                                                            try:
                                                                local_t2p_l179_3f91bb9e57_46 = True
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
                                                    nonlocal local_t2p_l177_6943ff4e80_19, local_t2p_l179_3f91bb9e57_46, local_t2p_l180_1b5db7117d_47
                                                    try:
                                                        value_67 = local_t2p_l180_1b5db7117d_47
                                                        value_68 = value_67 + 1.0
                                                        local_t2p_l180_1b5db7117d_47 = value_68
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
                                    value_69 = local_t2p_l179_3f91bb9e57_46
                                    if value_69:
                                        def value_70():
                                            nonlocal local_t2p_l177_6943ff4e80_19, local_t2p_l179_3f91bb9e57_46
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
                                    value_71 = local_t2p_l178_3fae759af4_35
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    value_73 = (value_72._fields[5].get() if value_72._addressed & (1 << 5) else value_72._fields[5])
                                    local_t2p_l181_d33c509333_73 = value_73
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_75 = local_t2p_l181_d33c509333_73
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
                                                nonlocal local_t2p_l177_6943ff4e80_19, local_t2p_l179_3f91bb9e57_46, local_t2p_l181_d33c509333_73
                                                with _roots.heap.statement_context:
                                                    value_79 = local_t2p_l173_06567c6827_2.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = local_t2p_l181_d33c509333_73
                                                    value_82 = _Cell(value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_80, value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    if value_83 is None:
                                                        raise PortableFault(1, None)
                                                    value_84 = value_83.get()
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = (value_84._fields[5].get() if value_84._addressed & (1 << 5) else value_84._fields[5])
                                                    local_t2p_l181_d33c509333_73 = value_85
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
                                    value_86 = local_t2p_l181_d33c509333_73
                                    value_87 = value_86 != 0.0
                                    if value_87:
                                        def value_88():
                                            nonlocal local_t2p_l177_6943ff4e80_19, local_t2p_l179_3f91bb9e57_46, local_t2p_l181_d33c509333_73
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
                                    value_89 = local_t2p_l173_06567c6827_2.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = local_t2p_l177_6943ff4e80_19
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("src")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_90, value_92, value_93)
                                    _stmt_stack[-1].append(value_94)
                                    local_t2p_l182_cadb927072_94 = value_94
                                    _roots.scopes[-1].append(local_t2p_l182_cadb927072_94)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l173_06567c6827_2.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l177_6943ff4e80_19
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell("type")
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_97, value_99, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    local_t2p_l183_c8ce4b4dfb_101 = value_101
                                    _roots.scopes[-1].append(local_t2p_l183_c8ce4b4dfb_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l182_cadb927072_94
                                    value_104 = value_103.tag
                                    value_105 = value_104 != 4
                                    if value_105:
                                        def value_106():
                                            nonlocal local_t2p_l177_6943ff4e80_19, local_t2p_l179_3f91bb9e57_46, local_t2p_l181_d33c509333_73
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
                                    value_107 = local_t2p_l183_c8ce4b4dfb_101
                                    value_108 = value_107.tag
                                    value_109 = value_108 == 4
                                    value_110 = value_109
                                    if value_109:
                                        value_111 = local_t2p_l183_c8ce4b4dfb_101
                                        if value_111.tag != 4:
                                            raise PortableFault(1, None)
                                        value_112 = value_111._read(0)
                                        value_113 = value_112 != ""
                                        value_110 = value_113
                                    value_114 = value_110
                                    if value_110:
                                        value_115 = local_t2p_l183_c8ce4b4dfb_101
                                        if value_115.tag != 4:
                                            raise PortableFault(1, None)
                                        value_116 = value_115._read(0)
                                        value_117 = value_116 != "text/javascript"
                                        value_114 = value_117
                                    if value_114:
                                        def value_118():
                                            nonlocal local_t2p_l177_6943ff4e80_19, local_t2p_l179_3f91bb9e57_46, local_t2p_l181_d33c509333_73
                                            _stmt_stack.append([])
                                            try:
                                                value_119 = _Cell("t2p: script type requires its original loading policy")
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_119)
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
                                    value_121 = local_t2p_l182_cadb927072_94
                                    if value_121.tag != 4:
                                        raise PortableFault(1, None)
                                    value_122 = value_121._read(0)
                                    local_t2p_l184_b59a86a168_122 = value_122
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_124 = local_t2p_l175_9a4619eb6b_4.get()
                                    _stmt_stack[-1].append(value_124)
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = local_t2p_l177_6943ff4e80_19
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
                                    local_t2p_l185_cf50a3ed13_128 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l186_9ff616a9ae_129 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_131 = local_t2p_l186_9ff616a9ae_129
                                                value_132 = local_t2p_l172_329f1406cf_1.get()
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
                                                    nonlocal local_t2p_l177_6943ff4e80_19, local_t2p_l179_3f91bb9e57_46, local_t2p_l181_d33c509333_73, local_t2p_l184_b59a86a168_122, local_t2p_l185_cf50a3ed13_128, local_t2p_l186_9ff616a9ae_129
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_140 = local_t2p_l172_329f1406cf_1.get()
                                                            _stmt_stack[-1].append(value_140)
                                                            if value_140 is None:
                                                                raise PortableFault(1, None)
                                                            value_141 = value_140.get()
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = local_t2p_l186_9ff616a9ae_129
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
                                                            value_148 = local_t2p_l184_b59a86a168_122
                                                            value_149 = value_147 != value_148
                                                            if value_149:
                                                                with _roots.heap.statement_context:
                                                                    raise _Continue()
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l187_a8ac76b31e_149 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_151 = local_t2p_l187_a8ac76b31e_149
                                                                        value_152 = local_t2p_l176_e12fe5541c_5.get()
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
                                                                            value_159 = local_t2p_l176_e12fe5541c_5.get()
                                                                            _stmt_stack[-1].append(value_159)
                                                                            if value_159 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_160 = value_159.get()
                                                                            _stmt_stack[-1].append(value_160)
                                                                            value_161 = local_t2p_l187_a8ac76b31e_149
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
                                                                            value_165 = local_t2p_l184_b59a86a168_122
                                                                            value_166 = value_164 == value_165
                                                                            if value_166:
                                                                                with _roots.heap.statement_context:
                                                                                    value_167 = _Cell("t2p: repeated script evaluation requires a fresh script instance")
                                                                                    _stmt_stack[-1].append(value_167)
                                                                                    value_168 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_167)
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
                                                                            value_169 = local_t2p_l187_a8ac76b31e_149
                                                                            value_170 = value_169 + 1.0
                                                                            local_t2p_l187_a8ac76b31e_149 = value_170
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
                                                            value_171 = local_t2p_l176_e12fe5541c_5.get()
                                                            _stmt_stack[-1].append(value_171)
                                                            if value_171 is None:
                                                                raise PortableFault(1, None)
                                                            value_172 = value_171.get()
                                                            _stmt_stack[-1].append(value_172)
                                                            value_173 = local_t2p_l184_b59a86a168_122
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
                                                            value_176 = local_t2p_l172_329f1406cf_1.get()
                                                            if value_176 is None:
                                                                raise PortableFault(1, None)
                                                            value_177 = value_176.get()
                                                            value_178 = local_t2p_l186_9ff616a9ae_129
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
                                                            local_t2p_l188_42f5e9db0d_183 = value_183
                                                            _roots.scopes[-1].append(local_t2p_l188_42f5e9db0d_183)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_185 = local_t2p_l171_a234491217_0.get()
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
                                                            value_190 = local_t2p_l188_42f5e9db0d_183
                                                            value_191 = _Cell(value_190)
                                                            _stmt_stack[-1].append(value_191)
                                                            def value_192(capture0):
                                                                def invoke():
                                                                    return fn_t2p_rt_browser_program_ts_t2p_static_fn__fcdc5a8df5(state, capture0)
                                                                def clone():
                                                                    value_193 = capture0.get()
                                                                    value_194 = _Cell(value_193)
                                                                    return value_192(value_194)
                                                                return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__fcdc5a8df5, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__fcdc5a8df5), (state, capture0,))
                                                            value_195 = _roots.keep(value_192(value_191))
                                                            if value_189 is None:
                                                                raise PortableFault(1, None)
                                                            value_196 = value_189.invoke(value_195)
                                                            _stmt_stack[-1].append(value_196)
                                                        try:
                                                            local_t2p_l185_cf50a3ed13_128 = True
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
                                                    nonlocal local_t2p_l177_6943ff4e80_19, local_t2p_l179_3f91bb9e57_46, local_t2p_l181_d33c509333_73, local_t2p_l184_b59a86a168_122, local_t2p_l185_cf50a3ed13_128, local_t2p_l186_9ff616a9ae_129
                                                    try:
                                                        value_198 = local_t2p_l186_9ff616a9ae_129
                                                        value_199 = value_198 + 1.0
                                                        local_t2p_l186_9ff616a9ae_129 = value_199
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
                                    value_200 = local_t2p_l171_a234491217_0.get()
                                    _stmt_stack[-1].append(value_200)
                                    if value_200 is None:
                                        raise PortableFault(1, None)
                                    value_201 = value_200.get()
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = (value_201._fields[3].get() if value_201._addressed & (1 << 3) else value_201._fields[3])
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = local_t2p_l171_a234491217_0.get()
                                    _stmt_stack[-1].append(value_204)
                                    if value_204 is None:
                                        raise PortableFault(1, None)
                                    value_205 = value_204.get()
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = (value_205._fields[1].get() if value_205._addressed & (1 << 1) else value_205._fields[1])
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = local_t2p_l177_6943ff4e80_19
                                    value_209 = _Cell(value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_207, value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = local_t2p_l185_cf50a3ed13_128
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
                                value_216 = local_t2p_l177_6943ff4e80_19
                                value_217 = value_216 + 1.0
                                local_t2p_l177_6943ff4e80_19 = value_217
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__5f581cb577 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__5f581cb577(state, local_t2p_l189_8a5c294126_0, local_t2p_l190_f685e4f0ec_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__5f581cb577"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__5f581cb577, unit_978244ecfe9e, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__5f581cb577:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__5f581cb577 = True
    with state._heap.frame(state, (local_t2p_l189_8a5c294126_0, local_t2p_l190_f685e4f0ec_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l191_cb775d94fb_2 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l192_b4c235048b_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l192_b4c235048b_3
                            value_6 = local_t2p_l190_f685e4f0ec_1.get()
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
                                value_13 = local_t2p_l191_cb775d94fb_2
                                value_14 = local_t2p_l192_b4c235048b_3
                                value_15 = value_14 == 0.0
                                if value_15:
                                    value_16 = ""
                                else:
                                    value_16 = " "
                                value_17 = local_t2p_l190_f685e4f0ec_1.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l192_b4c235048b_3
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
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = fn_t2p_rt_browser_program_ts_diagnostic_787_96c807cd39(state, value_23)
                                value_25 = value_16 + value_24
                                value_26 = value_13 + value_25
                                local_t2p_l191_cb775d94fb_2 = value_26
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_27 = local_t2p_l192_b4c235048b_3
                                value_28 = value_27 + 1.0
                                local_t2p_l192_b4c235048b_3 = value_28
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
                value_29 = local_t2p_l190_f685e4f0ec_1.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = len(value_30.cells)
                value_32 = int(value_31) & ((1 << 64) - 1)
                value_33 = float(value_32)
                value_34 = value_33 > 0.0
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l191_cb775d94fb_2
                        value_36 = value_35 + "\n"
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostStderrText_62_3b67e0ecf3(state, value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

def fn_t2p_rt_browser_program_ts_t2p_static_fn__911c740a87(state, local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__911c740a87"
    with state._heap.frame(state, (local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_program_ts_t2p_static_fn__94c4314c96(state, local_t2p_l195_c327a541d6_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__94c4314c96"
    with state._heap.frame(state, (local_t2p_l195_c327a541d6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__a6bac58e64 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__a6bac58e64(state, local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__a6bac58e64"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__a6bac58e64, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__a6bac58e64:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__a6bac58e64 = True
    with state._heap.frame(state, (local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l196_c7afb23433_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l197_205f8a75d2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_bf518388ca(state, value_4, value_6)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__a90791bca5 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__a90791bca5(state, local_t2p_l198_da5bf2b888_0):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__a90791bca5"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__a90791bca5, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__a90791bca5:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__a90791bca5 = True
    with state._heap.frame(state, (local_t2p_l198_da5bf2b888_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l198_da5bf2b888_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_program_ts_startIndexScri_4bf025224d(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l198_da5bf2b888_0.get()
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
                value_8 = local_t2p_l198_da5bf2b888_0.get()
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
                value_11 = local_t2p_l198_da5bf2b888_0.get()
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8ec6e6c042 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__8ec6e6c042(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, local_t2p_l201_6cec617665_2):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__8ec6e6c042"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8ec6e6c042, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8ec6e6c042:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8ec6e6c042 = True
    with state._heap.frame(state, (local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, local_t2p_l201_6cec617665_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l199_7c77063e68_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l200_41909c15b8_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l201_6cec617665_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_11, value_13, value_15)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3fa53f1139 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__3fa53f1139(state, local_t2p_l202_29620d5fd4_0, local_t2p_l203_4e0e49947a_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__3fa53f1139"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3fa53f1139, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3fa53f1139:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3fa53f1139 = True
    with state._heap.frame(state, (local_t2p_l202_29620d5fd4_0, local_t2p_l203_4e0e49947a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l202_29620d5fd4_0.get()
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
                value_9 = local_t2p_l202_29620d5fd4_0.get()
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
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_8, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l203_4e0e49947a_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_18, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__1cc9803293 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__1cc9803293(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__1cc9803293"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__1cc9803293, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__1cc9803293:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__1cc9803293 = True
    with state._heap.frame(state, (local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'URL': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__4308b9437a = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__4308b9437a(state, local_t2p_l206_5d7f623191_0, local_t2p_l207_f203ca8f52_1, local_t2p_l208_22c452a454_2):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__4308b9437a"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__4308b9437a, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__4308b9437a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__4308b9437a = True
    with state._heap.frame(state, (local_t2p_l206_5d7f623191_0, local_t2p_l207_f203ca8f52_1, local_t2p_l208_22c452a454_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l207_f203ca8f52_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: URL receiver missing")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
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
                value_9 = local_t2p_l208_22c452a454_2.get()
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
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_15)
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
                value_17 = local_t2p_l208_22c452a454_2.get()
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
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_22)
                local_t2p_l209_724b6680cc_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l208_22c452a454_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l210_0f00f135c2_28 = value_28
                _roots.scopes[-1].append(local_t2p_l210_0f00f135c2_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l209_724b6680cc_23
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l210_0f00f135c2_28
                value_33 = value_32.tag
                value_34 = value_33 == 0
                if value_34:
                    value_35 = ""
                else:
                    value_36 = local_t2p_l210_0f00f135c2_28
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_37)
                    value_35 = value_38
                value_39 = _Cell(value_35)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l210_0f00f135c2_28
                value_41 = value_40.tag
                value_42 = value_41 != 0
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = fn_t2p_rt_browser_program_ts_resolveEndpoin_96b886a30d(state, value_31, value_39, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l211_804722c2e7_44 = value_44
                _roots.scopes[-1].append(local_t2p_l211_804722c2e7_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l211_804722c2e7_44
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                value_49 = value_48 == ""
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_50 = _Cell("Failed to construct 'URL': Invalid URL")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_50)
                        _stmt_stack[-1].append(value_51)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_52 = local_t2p_l211_804722c2e7_44
                        value_53 = _Cell(value_52)
                        value_54 = _Vector([value_53], 1)
                        local_t2p_l212_c44a312e45_54 = _roots.bind(_Cell(value_54))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l212_c44a312e45_54)
                    value_57 = value_56
                local_t2p_l213_82c75efeee_57 = value_57
                _roots.scopes[-1].append(local_t2p_l213_82c75efeee_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l206_5d7f623191_0.get()
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l207_f203ca8f52_1.get()
                _stmt_stack[-1].append(value_60)
                if value_60.tag != 7:
                    raise PortableFault(1, None)
                value_61 = value_60._read(0)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l213_82c75efeee_57
                if not isinstance(value_59, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_59.check(state._heap, value_61, 1, "t2p: invalid weak-table handle")
                value_59.set_entry(value_61, value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3b64ff4b15 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__3b64ff4b15(state, local_t2p_l214_0cab2ba1c0_0, local_t2p_l215_d22d0faa12_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__3b64ff4b15"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3b64ff4b15, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3b64ff4b15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3b64ff4b15 = True
    with state._heap.frame(state, (local_t2p_l214_0cab2ba1c0_0, local_t2p_l215_d22d0faa12_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l216_8c17a7d239_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l216_8c17a7d239_3)
                    value_6 = value_5
                local_t2p_l217_b4ca42f6f8_6 = value_6
                _roots.scopes[-1].append(local_t2p_l217_b4ca42f6f8_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l215_d22d0faa12_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l214_0cab2ba1c0_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l215_d22d0faa12_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l217_b4ca42f6f8_6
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
                    value_19 = local_t2p_l217_b4ca42f6f8_6
                    value_11 = value_19
                local_t2p_l218_d0778f7314_19 = value_11
                _roots.scopes[-1].append(local_t2p_l218_d0778f7314_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l218_d0778f7314_19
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
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_27)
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
                value_29 = local_t2p_l218_d0778f7314_19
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8d59b1da60 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__8d59b1da60(state, local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2, local_t2p_l222_6f0d581dde_3):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__8d59b1da60"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8d59b1da60, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8d59b1da60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8d59b1da60 = True
    with state._heap.frame(state, (local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2, local_t2p_l222_6f0d581dde_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l219_02df5149c4_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l221_d6c300ab65_2.get()
                _stmt_stack[-1].append(value_6)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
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
                local_t2p_l223_5ab93ccfa9_11 = value_11
                _roots.scopes[-1].append(local_t2p_l223_5ab93ccfa9_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l220_e44eb8cb0e_1.get()
                value_14 = value_13 == "href"
                if value_14:
                    value_16 = local_t2p_l223_5ab93ccfa9_11
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                    value_15 = value_18
                else:
                    value_19 = local_t2p_l220_e44eb8cb0e_1.get()
                    value_20 = value_19 == "origin"
                    if value_20:
                        value_22 = local_t2p_l223_5ab93ccfa9_11
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = (value_23._fields[11].get() if value_23._addressed & (1 << 11) else value_23._fields[11])
                        value_21 = value_24
                    else:
                        value_25 = local_t2p_l220_e44eb8cb0e_1.get()
                        value_26 = value_25 == "protocol"
                        if value_26:
                            value_28 = local_t2p_l223_5ab93ccfa9_11
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                            value_27 = value_30
                        else:
                            value_31 = local_t2p_l220_e44eb8cb0e_1.get()
                            value_32 = value_31 == "username"
                            if value_32:
                                value_34 = local_t2p_l223_5ab93ccfa9_11
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = (value_35._fields[6].get() if value_35._addressed & (1 << 6) else value_35._fields[6])
                                value_33 = value_36
                            else:
                                value_37 = local_t2p_l220_e44eb8cb0e_1.get()
                                value_38 = value_37 == "password"
                                if value_38:
                                    value_40 = local_t2p_l223_5ab93ccfa9_11
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = (value_41._fields[7].get() if value_41._addressed & (1 << 7) else value_41._fields[7])
                                    value_39 = value_42
                                else:
                                    value_43 = local_t2p_l220_e44eb8cb0e_1.get()
                                    value_44 = value_43 == "host"
                                    if value_44:
                                        value_46 = local_t2p_l223_5ab93ccfa9_11
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = (value_47._fields[4].get() if value_47._addressed & (1 << 4) else value_47._fields[4])
                                        value_45 = value_48
                                    else:
                                        value_49 = local_t2p_l220_e44eb8cb0e_1.get()
                                        value_50 = value_49 == "hostname"
                                        if value_50:
                                            value_52 = local_t2p_l223_5ab93ccfa9_11
                                            if value_52 is None:
                                                raise PortableFault(1, None)
                                            value_53 = value_52.get()
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                                            value_51 = value_54
                                        else:
                                            value_55 = local_t2p_l220_e44eb8cb0e_1.get()
                                            value_56 = value_55 == "port"
                                            if value_56:
                                                value_58 = local_t2p_l223_5ab93ccfa9_11
                                                if value_58 is None:
                                                    raise PortableFault(1, None)
                                                value_59 = value_58.get()
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = (value_59._fields[5].get() if value_59._addressed & (1 << 5) else value_59._fields[5])
                                                value_57 = value_60
                                            else:
                                                value_61 = local_t2p_l220_e44eb8cb0e_1.get()
                                                value_62 = value_61 == "pathname"
                                                if value_62:
                                                    value_64 = local_t2p_l223_5ab93ccfa9_11
                                                    if value_64 is None:
                                                        raise PortableFault(1, None)
                                                    value_65 = value_64.get()
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = (value_65._fields[8].get() if value_65._addressed & (1 << 8) else value_65._fields[8])
                                                    value_63 = value_66
                                                else:
                                                    value_67 = local_t2p_l220_e44eb8cb0e_1.get()
                                                    value_68 = value_67 == "search"
                                                    if value_68:
                                                        value_70 = local_t2p_l223_5ab93ccfa9_11
                                                        if value_70 is None:
                                                            raise PortableFault(1, None)
                                                        value_71 = value_70.get()
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = (value_71._fields[9].get() if value_71._addressed & (1 << 9) else value_71._fields[9])
                                                        value_69 = value_72
                                                    else:
                                                        value_73 = local_t2p_l223_5ab93ccfa9_11
                                                        if value_73 is None:
                                                            raise PortableFault(1, None)
                                                        value_74 = value_73.get()
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = (value_74._fields[10].get() if value_74._addressed & (1 << 10) else value_74._fields[10])
                                                        value_69 = value_75
                                                    value_63 = value_69
                                                value_57 = value_63
                                            value_51 = value_57
                                        value_45 = value_51
                                    value_39 = value_45
                                value_33 = value_39
                            value_27 = value_33
                        value_21 = value_27
                    value_15 = value_21
                value_76 = _Cell(value_15)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_76)
                _stmt_stack[-1].append(value_77)
                _roots.operands[0].append(value_77)
                return value_77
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__fda72e3aaf = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__fda72e3aaf(state, local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2, local_t2p_l227_2d4d13c241_3):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__fda72e3aaf"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__fda72e3aaf, unit_244ecdbd82c0, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__fda72e3aaf:
        from pcc_node_runtime.runtime.units.runtime_source import node_http_location_984addf571 as unit_244ecdbd82c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__fda72e3aaf = True
    with state._heap.frame(state, (local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2, local_t2p_l227_2d4d13c241_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l224_cf6aece5de_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l226_6c9e9c148d_2.get()
                _stmt_stack[-1].append(value_6)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l228_6a7fb1bc94_7 = value_7
                _roots.scopes[-1].append(local_t2p_l228_6a7fb1bc94_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l225_a8efe57cb0_1.get()
                value_10 = value_9 != "protocol"
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l225_a8efe57cb0_1.get()
                        value_12 = "t2p: URL setter not admitted for " + value_11
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_13)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_15 = local_t2p_l227_2d4d13c241_3.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(0.0)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_19)
                        value_21 = value_20.encode('utf-16-le')
                        def value_22(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_23 = _roots.keep(value_22(value_21))
                        local_t2p_l229_5aaa784563_23 = _roots.bind(_Cell(value_23))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l229_5aaa784563_23)
                    value_26 = value_25
                local_t2p_l230_8e22a7c75d_26 = value_26
                _roots.scopes[-1].append(local_t2p_l230_8e22a7c75d_26)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l231_a364d5672e_27 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_29 = local_t2p_l231_a364d5672e_27
                        value_30 = local_t2p_l230_8e22a7c75d_26
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = len(value_31.cells)
                        value_33 = int(value_32) & ((1 << 64) - 1)
                        value_34 = float(value_33)
                        value_35 = value_29 < value_34
                        value_36 = value_35
                        if value_35:
                            value_37 = local_t2p_l230_8e22a7c75d_26
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            value_39 = local_t2p_l231_a364d5672e_27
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
                            value_43 = value_42 != 58.0
                            value_36 = value_43
                        value_44 = value_36
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_44:
                        break
                    try:
                        try:
                            value_45 = local_t2p_l231_a364d5672e_27
                            value_46 = value_45 + 1.0
                            local_t2p_l231_a364d5672e_27 = value_46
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
                value_47 = local_t2p_l228_6a7fb1bc94_7
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = 0.0
                if math.isnan(value_49):
                    value_49 = 0
                elif math.isinf(value_49):
                    value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                else:
                    value_49 = int(value_49)
                value_50 = int(value_49) & ((1 << 64) - 1)
                if value_50 < 0 or value_50 >= len(value_48.cells):
                    raise PortableFault(1, None)
                value_51 = value_48.cells[value_50].get()
                local_t2p_l232_30d45adcf1_51 = value_51
                _roots.scopes[-1].append(local_t2p_l232_30d45adcf1_51)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_53 = local_t2p_l232_30d45adcf1_51
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                        value_56 = value_55.encode('utf-16-le')
                        def value_57(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_58 = value_57(value_56)
                        local_t2p_l233_e0ea624ee3_58 = _roots.bind(_Cell(value_58))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = _roots.keep(local_t2p_l233_e0ea624ee3_58)
                    value_61 = value_60
                local_t2p_l234_99f8724dff_61 = value_61
                _roots.scopes[-1].append(local_t2p_l234_99f8724dff_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l230_8e22a7c75d_26
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _stmt_stack[-1].append(value_64)
                value_65 = 0.0
                if math.isnan(value_65):
                    value_65 = 0
                elif math.isinf(value_65):
                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                else:
                    value_65 = int(value_65)
                value_66 = int(value_65) & ((1 << 64) - 1)
                value_67 = local_t2p_l231_a364d5672e_27
                value_68 = value_67
                if math.isnan(value_68):
                    value_68 = 0
                elif math.isinf(value_68):
                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                else:
                    value_68 = int(value_68)
                value_69 = int(value_68) & ((1 << 64) - 1)
                if value_66 < 0 or value_69 < value_66 or value_69 > len(value_64.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_70 = _roots.keep(bytearray())
                for value_71 in range(value_66, value_69):
                    value_72 = _roots.keep(value_64.cells[value_71].get())
                    if not (0 <= value_72 <= 65535) or int(value_72) != value_72:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_73 = int(value_72)
                    value_70.append(value_73 & 255)
                    value_70.append(value_73 >> 8)
                try:
                    value_74 = value_70.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_75 = local_t2p_l234_99f8724dff_61
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _stmt_stack[-1].append(value_76)
                with _roots.heap.scope_context:
                    try:
                        value_77 = local_t2p_l232_30d45adcf1_51
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        value_79 = (value_78._fields[2].get() if value_78._addressed & (1 << 2) else value_78._fields[2])
                        value_80 = value_79.encode('utf-16-le')
                        def value_81(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_82 = value_81(value_80)
                        local_t2p_l235_26c22d455c_82 = _roots.bind(_Cell(value_82))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l235_26c22d455c_82)
                    value_85 = value_84
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _stmt_stack[-1].append(value_86)
                value_87 = len(value_86.cells)
                value_88 = int(value_87) & ((1 << 64) - 1)
                value_89 = float(value_88)
                value_90 = value_89 - 1.0
                value_91 = value_90
                if math.isnan(value_91):
                    value_91 = 0
                elif math.isinf(value_91):
                    value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                else:
                    value_91 = int(value_91)
                value_92 = int(value_91) & ((1 << 64) - 1)
                value_93 = local_t2p_l234_99f8724dff_61
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                _stmt_stack[-1].append(value_94)
                value_95 = len(value_94.cells)
                value_96 = int(value_95) & ((1 << 64) - 1)
                value_97 = float(value_96)
                value_98 = value_97
                if math.isnan(value_98):
                    value_98 = 0
                elif math.isinf(value_98):
                    value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                else:
                    value_98 = int(value_98)
                value_99 = int(value_98) & ((1 << 64) - 1)
                if value_92 < 0 or value_99 < value_92 or value_99 > len(value_76.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_100 = _roots.keep(bytearray())
                for value_101 in range(value_92, value_99):
                    value_102 = _roots.keep(value_76.cells[value_101].get())
                    if not (0 <= value_102 <= 65535) or int(value_102) != value_102:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_103 = int(value_102)
                    value_100.append(value_103 & 255)
                    value_100.append(value_103 >> 8)
                try:
                    value_104 = value_100.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_105 = value_74 + value_104
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(True)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_106, value_107)
                _stmt_stack[-1].append(value_108)
                local_t2p_l236_fe30b3e5b5_108 = value_108
                _roots.scopes[-1].append(local_t2p_l236_fe30b3e5b5_108)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l236_fe30b3e5b5_108
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110.get()
                _stmt_stack[-1].append(value_111)
                value_112 = (value_111._fields[0].get() if value_111._addressed & (1 << 0) else value_111._fields[0])
                value_113 = value_112
                if value_112:
                    value_114 = local_t2p_l236_fe30b3e5b5_108
                    if value_114 is None:
                        raise PortableFault(1, None)
                    value_115 = value_114.get()
                    _stmt_stack[-1].append(value_115)
                    value_116 = (value_115._fields[1].get() if value_115._addressed & (1 << 1) else value_115._fields[1])
                    value_117 = value_116 != ""
                    value_113 = value_117
                if value_113:
                    try:
                        value_118 = None
                        try:
                            value_120 = local_t2p_l228_6a7fb1bc94_7
                            if value_120 is None:
                                raise PortableFault(1, None)
                            value_121 = value_120.get()
                            value_119 = value_121
                        except PortableFault as value_122:
                            value_118 = value_122
                            value_119 = None
                        value_123 = 0.0
                        if math.isnan(value_123):
                            value_123 = 0
                        elif math.isinf(value_123):
                            value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                        else:
                            value_123 = int(value_123)
                        value_124 = int(value_123) & ((1 << 64) - 1)
                        value_125 = local_t2p_l236_fe30b3e5b5_108
                        if value_118 is not None:
                            raise value_118
                        if value_124 < 0 or value_124 >= len(value_119.cells):
                            raise PortableFault(1, None)
                        value_119.cells[value_124].value = value_125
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
                value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_126)
                _roots.operands[0].append(value_126)
                return value_126
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__5fbfc9502f = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__5fbfc9502f(state, local_t2p_l237_c486ecb3d7_0, local_t2p_l238_82cc8a8f4f_1, local_t2p_l239_4a1fc9c484_2):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__5fbfc9502f"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__5fbfc9502f, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__5fbfc9502f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__5fbfc9502f = True
    with state._heap.frame(state, (local_t2p_l237_c486ecb3d7_0, local_t2p_l238_82cc8a8f4f_1, local_t2p_l239_4a1fc9c484_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l237_c486ecb3d7_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l238_82cc8a8f4f_1.get()
                _stmt_stack[-1].append(value_5)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_6 = value_4.invoke(value_5)
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = 0.0
                if math.isnan(value_8):
                    value_8 = 0
                elif math.isinf(value_8):
                    value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
                else:
                    value_8 = int(value_8)
                value_9 = int(value_8) & ((1 << 64) - 1)
                if value_9 < 0 or value_9 >= len(value_7.cells):
                    raise PortableFault(1, None)
                value_10 = value_7.cells[value_9].get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_13)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b75b6b843b = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__b75b6b843b(state, local_t2p_l240_b2de68daa3_0, local_t2p_l241_ea025e53d8_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__b75b6b843b"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b75b6b843b, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b75b6b843b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b75b6b843b = True
    with state._heap.frame(state, (local_t2p_l240_b2de68daa3_0, local_t2p_l241_ea025e53d8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l242_b6edf2537f_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l242_b6edf2537f_3)
                    value_6 = value_5
                local_t2p_l243_ca8ea9adc4_6 = value_6
                _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l241_ea025e53d8_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l240_b2de68daa3_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l241_ea025e53d8_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l243_ca8ea9adc4_6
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
                    value_19 = local_t2p_l243_ca8ea9adc4_6
                    value_11 = value_19
                local_t2p_l244_a1c0e986e2_19 = value_11
                _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l244_a1c0e986e2_19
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
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_27)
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
                value_29 = local_t2p_l244_a1c0e986e2_19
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e93bc3d16e = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__e93bc3d16e(state, local_t2p_l245_2dbae27358_0, local_t2p_l246_0cb76d6b74_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__e93bc3d16e"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e93bc3d16e, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e93bc3d16e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e93bc3d16e = True
    with state._heap.frame(state, (local_t2p_l245_2dbae27358_0, local_t2p_l246_0cb76d6b74_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'WebSocket': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b546f17e00 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__b546f17e00(state, local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3, local_t2p_l251_ee109d0e5e_4, local_t2p_l252_8ef0626be3_5):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__b546f17e00"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b546f17e00, unit_244ecdbd82c0, unit_51fda80c043a, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b546f17e00:
        from pcc_node_runtime.runtime.units.runtime_source import node_http_location_984addf571 as unit_244ecdbd82c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b546f17e00 = True
    with state._heap.frame(state, (local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3, local_t2p_l251_ee109d0e5e_4, local_t2p_l252_8ef0626be3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l251_ee109d0e5e_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: missing WebSocket receiver")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_10)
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
                value_12 = local_t2p_l252_8ef0626be3_5.get()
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
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_18)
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
                value_20 = local_t2p_l252_8ef0626be3_5.get()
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
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_25)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l253_976a7ba71d_29 = value_29
                _roots.scopes[-1].append(local_t2p_l253_976a7ba71d_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l253_976a7ba71d_29
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                value_34 = value_33 != "wss:"
                value_35 = value_34
                if not value_34:
                    value_36 = local_t2p_l253_976a7ba71d_29
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    _stmt_stack[-1].append(value_37)
                    value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                    value_39 = value_38 != "workspace.invalid"
                    value_35 = value_39
                value_40 = value_35
                if not value_35:
                    value_41 = local_t2p_l253_976a7ba71d_29
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = (value_42._fields[5].get() if value_42._addressed & (1 << 5) else value_42._fields[5])
                    value_44 = value_43 != ""
                    value_40 = value_44
                value_45 = value_40
                if not value_40:
                    value_46 = local_t2p_l253_976a7ba71d_29
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    _stmt_stack[-1].append(value_47)
                    value_48 = (value_47._fields[10].get() if value_47._addressed & (1 << 10) else value_47._fields[10])
                    value_49 = value_48 != ""
                    value_45 = value_49
                value_50 = value_45
                if not value_45:
                    value_51 = local_t2p_l253_976a7ba71d_29
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    _stmt_stack[-1].append(value_52)
                    value_53 = (value_52._fields[6].get() if value_52._addressed & (1 << 6) else value_52._fields[6])
                    value_54 = value_53 != ""
                    value_50 = value_54
                value_55 = value_50
                if not value_50:
                    value_56 = local_t2p_l253_976a7ba71d_29
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_58 = (value_57._fields[7].get() if value_57._addressed & (1 << 7) else value_57._fields[7])
                    value_59 = value_58 != ""
                    value_55 = value_59
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_60 = _Cell("t2p: WebSocket outside the offline document policy needs a real transport")
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_60)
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
                value_62 = local_t2p_l253_976a7ba71d_29
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = (value_63._fields[9].get() if value_63._addressed & (1 << 9) else value_63._fields[9])
                value_65 = value_64 != ""
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_66 = _Cell("t2p: selected desktop stream requires a plain path")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_66)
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
                value_68 = local_t2p_l249_fdaedc4341_2.get()
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l249_fdaedc4341_2.get()
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                value_71 = value_70 + 1.0
                if value_68 is None:
                    raise PortableFault(1, None)
                value_68.value = value_71
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_72 = local_t2p_l251_ee109d0e5e_4.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l249_fdaedc4341_2.get()
                        _stmt_stack[-1].append(value_73)
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73.get()
                        value_75 = local_t2p_l253_976a7ba71d_29
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = (value_76._fields[8].get() if value_76._addressed & (1 << 8) else value_76._fields[8])
                        value_78 = local_t2p_l253_976a7ba71d_29
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = (value_79._fields[11].get() if value_79._addressed & (1 << 11) else value_79._fields[11])
                        value_81 = _roots.keep(Type_t2p_rt_browser_program_ts_DocumentSocket_559415a050(value_72, 0.0, value_74, value_77, value_80, False))
                        local_t2p_l254_9eb1c5a67d_81 = _roots.bind(_Cell(value_81))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = _roots.keep(local_t2p_l254_9eb1c5a67d_81)
                    value_84 = value_83
                local_t2p_l255_f3b5395029_84 = value_84
                _roots.scopes[-1].append(local_t2p_l255_f3b5395029_84)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_86 = local_t2p_l255_f3b5395029_84
                        value_87 = _Cell(value_86)
                        value_88 = _Vector([value_87], 1)
                        local_t2p_l256_f6bd75e590_88 = _roots.bind(_Cell(value_88))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = _roots.keep(local_t2p_l256_f6bd75e590_88)
                    value_91 = value_90
                local_t2p_l257_5f50f1db47_91 = value_91
                _roots.scopes[-1].append(local_t2p_l257_5f50f1db47_91)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l250_56655f14ae_3.get()
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l251_ee109d0e5e_4.get()
                _stmt_stack[-1].append(value_94)
                if value_94.tag != 7:
                    raise PortableFault(1, None)
                value_95 = value_94._read(0)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l257_5f50f1db47_91
                if not isinstance(value_93, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_93.check(state._heap, value_95, 1, "t2p: invalid weak-table handle")
                value_93.set_entry(value_95, value_96)
            except (_Return, _Thrown) as _stmt_error:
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
                value_97 = None
                try:
                    value_99 = local_t2p_l251_ee109d0e5e_4.get()
                    if value_99.tag != 7:
                        raise PortableFault(1, None)
                    value_100 = value_99._read(0)
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100.get()
                    value_98 = value_101
                except PortableFault as value_102:
                    value_97 = value_102
                    value_98 = None
                if value_97 is not None:
                    raise value_97
                value_98._cell(9).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l251_ee109d0e5e_4.get()
                _stmt_stack[-1].append(value_103)
                if value_103.tag != 7:
                    raise PortableFault(1, None)
                value_104 = value_103._read(0)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("url")
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l253_976a7ba71d_29
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107.get()
                _stmt_stack[-1].append(value_108)
                value_109 = (value_108._fields[1].get() if value_108._addressed & (1 << 1) else value_108._fields[1])
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(True)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(False)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(False)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_105, value_106, value_112, value_113, value_114, value_115)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_117 = local_t2p_l247_8ba40fafca_0.get()
                _stmt_stack[-1].append(value_117)
                if value_117 is None:
                    raise PortableFault(1, None)
                value_118 = value_117.get()
                _stmt_stack[-1].append(value_118)
                value_119 = (value_118._fields[3].get() if value_118._addressed & (1 << 3) else value_118._fields[3])
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l251_ee109d0e5e_4.get()
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_120, value_122)
                _stmt_stack[-1].append(value_123)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_124 = local_t2p_l248_babe08786a_1.get()
                _stmt_stack[-1].append(value_124)
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124.get()
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l255_f3b5395029_84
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
            _stmt_stack.append([])
            try:
                value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_129)
                _roots.operands[0].append(value_129)
                return value_129
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__72586c20cd = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__72586c20cd(state, local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__72586c20cd"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__72586c20cd, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__72586c20cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__72586c20cd = True
    with state._heap.frame(state, (local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l258_e93f55970c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l259_a965fa378c_1.get()
                _stmt_stack[-1].append(value_5)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_6 = value_4.invoke(value_5)
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_9)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__0829061422 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__0829061422(state, local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1, local_t2p_l263_8a9df07565_2, local_t2p_l264_f5e4a8caf5_3, local_t2p_l265_b22032509d_4):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__0829061422"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__0829061422, unit_557cc4ea44b0, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__0829061422:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__0829061422 = True
    with state._heap.frame(state, (local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1, local_t2p_l263_8a9df07565_2, local_t2p_l264_f5e4a8caf5_3, local_t2p_l265_b22032509d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l263_8a9df07565_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l264_f5e4a8caf5_3.get()
                _stmt_stack[-1].append(value_7)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_8 = value_6.invoke(value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l266_fee92970db_8 = value_8
                _roots.scopes[-1].append(local_t2p_l266_fee92970db_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l266_fee92970db_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = value_12 == 0.0
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l261_2cf8e99793_0.get()
                        _stmt_stack[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("InvalidStateError")
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("WebSocket is still connecting.")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1ed7532854(state, value_17, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        raise _Thrown("_exception_e18b50ad06c684", value_20, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l266_fee92970db_8
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                value_24 = value_23 != 1.0
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_25)
                        raise _Return(value_25)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l265_b22032509d_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l267_652bd99482_29 = value_29
                _roots.scopes[-1].append(local_t2p_l267_652bd99482_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l267_652bd99482_29
                value_32 = value_31.tag
                value_33 = value_32 != 4
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = _Cell("t2p: desktop socket requires a text message")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_34)
                        _stmt_stack[-1].append(value_35)
                        raise _Return(value_35)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l262_1a84a42345_1.get()
                _stmt_stack[-1].append(value_36)
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = 0.0
                if math.isnan(value_38):
                    value_38 = 0
                elif math.isinf(value_38):
                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                else:
                    value_38 = int(value_38)
                value_39 = int(value_38) & ((1 << 64) - 1)
                if value_39 < 0 or value_39 >= len(value_37.cells):
                    raise PortableFault(1, None)
                value_40 = value_37.cells[value_39].get()
                _stmt_stack[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l266_fee92970db_8
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                value_46 = local_t2p_l267_652bd99482_29
                if value_46.tag != 4:
                    raise PortableFault(1, None)
                value_47 = value_46._read(0)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_48 = value_42.invoke(3.0, value_45, "", value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l268_7121389634_48 = value_48
                _roots.scopes[-1].append(local_t2p_l268_7121389634_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l268_7121389634_48
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                value_53 = value_52 != 1.0
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_54 = _Cell("t2p: desktop socket send failed")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_54)
                        _stmt_stack[-1].append(value_55)
                        raise _Return(value_55)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__d174de1489 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__d174de1489(state, local_t2p_l269_2fffba3d24_0, local_t2p_l270_e75ef8568a_1, local_t2p_l271_bf8de92c10_2):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__d174de1489"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__d174de1489, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__d174de1489:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__d174de1489 = True
    with state._heap.frame(state, (local_t2p_l269_2fffba3d24_0, local_t2p_l270_e75ef8568a_1, local_t2p_l271_bf8de92c10_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l269_2fffba3d24_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l270_e75ef8568a_1.get()
                _stmt_stack[-1].append(value_5)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_6 = value_4.invoke(value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l272_de3e04135b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l272_de3e04135b_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l271_bf8de92c10_2.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_12 != 0.0
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: WebSocket close code and reason need validation")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_14)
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
                value_16 = local_t2p_l272_de3e04135b_6
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                value_19 = value_18 < 2.0
                if value_19:
                    try:
                        value_20 = None
                        try:
                            value_22 = local_t2p_l272_de3e04135b_6
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_21 = value_23
                        except PortableFault as value_24:
                            value_20 = value_24
                            value_21 = None
                        if value_20 is not None:
                            raise value_20
                        value_21._cell(1).value = 2.0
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
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9880b04eaf = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__9880b04eaf(state, local_t2p_l273_599ca134c8_0, local_t2p_l274_814c01004e_1, local_t2p_l275_13f950b6f8_2, local_t2p_l276_55f02fefb6_3, local_t2p_l277_0aa4415d08_4):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__9880b04eaf"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9880b04eaf, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9880b04eaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9880b04eaf = True
    with state._heap.frame(state, (local_t2p_l273_599ca134c8_0, local_t2p_l274_814c01004e_1, local_t2p_l275_13f950b6f8_2, local_t2p_l276_55f02fefb6_3, local_t2p_l277_0aa4415d08_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l273_599ca134c8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l277_0aa4415d08_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_12)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l277_0aa4415d08_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_browser_program_ts_documentPost_2_c5ae53980b(state, value_7, value_14, value_19)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e5f1049c94 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__e5f1049c94(state, local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, local_t2p_l281_864fd093f5_3, local_t2p_l282_eccd916f33_4):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__e5f1049c94"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e5f1049c94, unit_51fda80c043a, unit_6ae9d39a37b1, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_b33da46ed721, unit_e90ebee151f7
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e5f1049c94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e5f1049c94 = True
    with state._heap.frame(state, (local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, local_t2p_l281_864fd093f5_3, local_t2p_l282_eccd916f33_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l280_ccb2842d97_2.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = value_7 == "message"
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l282_eccd916f33_4.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l278_ed361bf816_0.get()
                        _stmt_stack[-1].append(value_11)
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l281_864fd093f5_3.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l279_6d31a1df08_1.get()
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
                        value_27 = local_t2p_l280_ccb2842d97_2.get()
                        _stmt_stack[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = value_28 == "open"
                        if value_29:
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l282_eccd916f33_4.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l278_ed361bf816_0.get()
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
                                    value_45 = local_t2p_l280_ccb2842d97_2.get()
                                    _stmt_stack[-1].append(value_45)
                                    if value_45 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.get()
                                    value_47 = value_46 == "error"
                                    if value_47:
                                        def value_48():
                                            with _roots.heap.statement_context:
                                                value_49 = local_t2p_l282_eccd916f33_4.get()
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = local_t2p_l278_ed361bf816_0.get()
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
                                    value_64 = local_t2p_l278_ed361bf816_0.get()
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
                                                value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
                                    value_71 = local_t2p_l278_ed361bf816_0.get()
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
                                    local_t2p_l283_a60f7df81f_81 = _roots.bind(_Cell(value_81))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l283_a60f7df81f_81.get()
                                    _stmt_stack[-1].append(value_83)
                                    if value_83 is None:
                                        raise PortableFault(1, None)
                                    value_84 = value_83.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = (value_84._fields[3].get() if value_84._addressed & (1 << 3) else value_84._fields[3])
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = value_85.tag
                                    value_87 = value_86 == 7
                                    if value_87:
                                        def value_88():
                                            with _roots.heap.statement_context:
                                                value_89 = local_t2p_l283_a60f7df81f_81.get()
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
                                                value_95 = local_t2p_l280_ccb2842d97_2.get()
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
                                                value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = _Cell(value_100)
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell(True)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = _Cell(False)
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = _Cell(False)
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_93, value_94, value_101, value_102, value_103, value_104)
                                            with _roots.heap.statement_context:
                                                value_106 = local_t2p_l283_a60f7df81f_81.get()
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
                                                value_113 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_112)
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = _Cell(value_113)
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = _Cell(True)
                                                _stmt_stack[-1].append(value_115)
                                                value_116 = _Cell(False)
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = _Cell(False)
                                                _stmt_stack[-1].append(value_117)
                                                value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_110, value_111, value_114, value_115, value_116, value_117)
                                            with _roots.heap.statement_context:
                                                value_119 = local_t2p_l283_a60f7df81f_81.get()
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
                                                value_125 = local_t2p_l280_ccb2842d97_2.get()
                                                _stmt_stack[-1].append(value_125)
                                                if value_125 is None:
                                                    raise PortableFault(1, None)
                                                value_126 = value_125.get()
                                                value_127 = value_126 == "close"
                                                value_128 = _Cell(value_127)
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_128)
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = _Cell(value_129)
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = _Cell(True)
                                                _stmt_stack[-1].append(value_131)
                                                value_132 = _Cell(False)
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = _Cell(False)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_123, value_124, value_130, value_131, value_132, value_133)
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
                                    value_135 = local_t2p_l282_eccd916f33_4.get()
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = local_t2p_l283_a60f7df81f_81.get()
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
                value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3f6211050c = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__3f6211050c(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__3f6211050c"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3f6211050c, unit_3d0c4d3b503e, unit_51fda80c043a, unit_59e5b5f655e4, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3f6211050c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import node_fetch_24d56abf56 as unit_59e5b5f655e4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3f6211050c = True
    with state._heap.frame(state, (local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l285_2425caa580_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 == 7
                value_8 = value_7
                if value_7:
                    value_9 = local_t2p_l285_2425caa580_1.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell("aborted")
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                    value_8 = value_16
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l285_2425caa580_1.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l285_2425caa580_1.get()
                                _stmt_stack[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell("reason")
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _roots.keep(_Vector([value_31], 1))
                                local_t2p_l286_8dc26dbca8_32 = _roots.bind(_Cell(value_32))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = _roots.keep(local_t2p_l286_8dc26dbca8_32)
                            value_35 = value_34
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_22, value_24, value_36)
                        _stmt_stack[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_38)
                local_t2p_l287_01dde00aec_38 = value_38
                _roots.scopes[-1].append(local_t2p_l287_01dde00aec_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l284_dfa7d30a39_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = fn_t2p_rt_browser_program_ts_transports_174_0a42aca369(state, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l288_8122bdc4d3_42 = value_42
                _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_42)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l289_4cb4af9464_43 = 404.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                _stmt_stack[-1].append(value_45)
                local_t2p_l290_3751000242_45 = _roots.bind(_Cell(value_45))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l288_8122bdc4d3_42
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                value_49 = len(value_48.cells)
                value_50 = int(value_49) & ((1 << 64) - 1)
                value_51 = float(value_50)
                value_52 = value_51 != 0.0
                if value_52:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l288_8122bdc4d3_42
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = 0.0
                            if math.isnan(value_55):
                                value_55 = 0
                            elif math.isinf(value_55):
                                value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                            else:
                                value_55 = int(value_55)
                            value_56 = int(value_55) & ((1 << 64) - 1)
                            if value_56 < 0 or value_56 >= len(value_54.cells):
                                raise PortableFault(1, None)
                            value_57 = value_54.cells[value_56].get()
                            _stmt_stack[-1].append(value_57)
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57.get()
                            _stmt_stack[-1].append(value_58)
                            value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l285_2425caa580_1.get()
                            _stmt_stack[-1].append(value_60)
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                            value_63 = local_t2p_l285_2425caa580_1.get()
                            _stmt_stack[-1].append(value_63)
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = (value_64._fields[3].get() if value_64._addressed & (1 << 3) else value_64._fields[3])
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_66 = value_59.invoke(1.0, 0.0, value_62, value_65)
                            _stmt_stack[-1].append(value_66)
                            local_t2p_l291_5809a249c8_66 = value_66
                            _roots.scopes[-1].append(local_t2p_l291_5809a249c8_66)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_68 = local_t2p_l291_5809a249c8_66
                            if value_68 is None:
                                raise PortableFault(1, None)
                            value_69 = value_68.get()
                            _stmt_stack[-1].append(value_69)
                            value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                            value_71 = value_70 < 200.0
                            value_72 = value_71
                            if not value_71:
                                value_73 = local_t2p_l291_5809a249c8_66
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                                value_76 = value_75 > 599.0
                                value_72 = value_76
                            if value_72:
                                _stmt_stack.append([])
                                try:
                                    value_77 = _Cell("t2p: desktop HTTP status required")
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_77)
                                    _stmt_stack[-1].append(value_78)
                                    _roots.operands[0].append(value_78)
                                    return value_78
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_79 = local_t2p_l291_5809a249c8_66
                            if value_79 is None:
                                raise PortableFault(1, None)
                            value_80 = value_79.get()
                            value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                            local_t2p_l289_4cb4af9464_43 = value_81
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_82 = local_t2p_l289_4cb4af9464_43
                            value_83 = value_82 != 204.0
                            value_84 = value_83
                            if value_83:
                                value_85 = local_t2p_l289_4cb4af9464_43
                                value_86 = value_85 != 205.0
                                value_84 = value_86
                            value_87 = value_84
                            if value_84:
                                value_88 = local_t2p_l289_4cb4af9464_43
                                value_89 = value_88 != 304.0
                                value_87 = value_89
                            if value_87:
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l291_5809a249c8_66
                                    if value_90 is None:
                                        raise PortableFault(1, None)
                                    value_91 = value_90.get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_93)
                                    _stmt_stack[-1].append(value_94)
                                    local_t2p_l290_3751000242_45.value = value_94
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_95)
                            local_t2p_l292_88a9b18506_95 = value_95
                            _roots.scopes[-1].append(local_t2p_l292_88a9b18506_95)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_97 = local_t2p_l292_88a9b18506_95
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell("content-type")
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell("application/json")
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_98, value_99, value_102)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_104 = local_t2p_l287_01dde00aec_38
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell("headers")
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l292_88a9b18506_95
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_105, value_106, value_108)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_110 = local_t2p_l287_01dde00aec_38
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell("status")
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l289_4cb4af9464_43
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_111, value_112, value_116)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_118 = _Cell("Response")
                _stmt_stack[-1].append(value_118)
                value_119 = unit_59e5b5f655e4.fn_t2p_rt_node_fetch_ts_jsNodeFetchBinding__0234065633(state, value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                with _roots.heap.scope_context:
                    try:
                        value_121 = local_t2p_l290_3751000242_45.get()
                        value_122 = _Cell(value_121)
                        value_123 = local_t2p_l287_01dde00aec_38
                        value_124 = _Cell(value_123)
                        value_125 = _Vector([value_122, value_124], 2)
                        local_t2p_l293_f687b2b006_125 = _roots.bind(_Cell(value_125))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_127 = _roots.keep(local_t2p_l293_f687b2b006_125)
                    value_128 = value_127
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_120, value_129)
                _stmt_stack[-1].append(value_130)
                local_t2p_l294_45012bf809_130 = value_130
                _roots.scopes[-1].append(local_t2p_l294_45012bf809_130)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_132 = local_t2p_l285_2425caa580_1.get()
                _stmt_stack[-1].append(value_132)
                if value_132 is None:
                    raise PortableFault(1, None)
                value_133 = value_132.get()
                _stmt_stack[-1].append(value_133)
                value_134 = (value_133._fields[0].get() if value_133._addressed & (1 << 0) else value_133._fields[0])
                _stmt_stack[-1].append(value_134)
                if value_134 is None:
                    raise PortableFault(1, None)
                value_135 = value_134.get()
                _stmt_stack[-1].append(value_135)
                value_136 = (value_135._fields[1].get() if value_135._addressed & (1 << 1) else value_135._fields[1])
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                with _roots.heap.scope_context:
                    try:
                        value_140 = local_t2p_l294_45012bf809_130
                        value_141 = _Cell(value_140)
                        value_142 = _Vector([value_141], 1)
                        local_t2p_l295_2000fa4f39_142 = _roots.bind(_Cell(value_142))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_144 = _roots.keep(local_t2p_l295_2000fa4f39_142)
                    value_145 = value_144
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_137, value_139, value_146)
                _stmt_stack[-1].append(value_147)
                _roots.operands[0].append(value_147)
                return value_147
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_program_ts_authorSheets_3_7f1496e85c(state):
    "Generated function: fn_t2p_rt_browser_program_ts_authorSheets_3_7f1496e85c"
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

def fn_t2p_rt_browser_program_ts_indexScripts_4_e14172e7b1(state):
    "Generated function: fn_t2p_rt_browser_program_ts_indexScripts_4_e14172e7b1"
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

def fn_t2p_rt_browser_program_ts_scriptResource_3f4759ad40(state):
    "Generated function: fn_t2p_rt_browser_program_ts_scriptResource_3f4759ad40"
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

def fn_t2p_rt_browser_program_ts_channels_17354_f07cd12a52(state):
    "Generated function: fn_t2p_rt_browser_program_ts_channels_17354_f07cd12a52"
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

def fn_t2p_rt_browser_program_ts_documentSocket_410561da4b(state):
    "Generated function: fn_t2p_rt_browser_program_ts_documentSocket_410561da4b"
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

def fn_t2p_rt_browser_program_ts_documentReques_f85b0e1f2b(state):
    "Generated function: fn_t2p_rt_browser_program_ts_documentReques_f85b0e1f2b"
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
