# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_menu_order_ts_JsMenuIntr_f9391b167e(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d656e755f6f726465725f7473_s4a734d656e75496e7472696e736963735f333237"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_array_dbe42cc09c(self):
        return self._cell(0)

    @property
    def _slot_methods_3f3867313a(self):
        return self._cell(1)

    @property
    def _slot_object_2958d416d0(self):
        return self._cell(2)

    @property
    def _slot_hasOwn_0a3f6b2efb(self):
        return self._cell(3)

    @property
    def _slot_isArray_5d1f973152(self):
        return self._cell(4)

_linked_fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba = False
def fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba(state):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba"
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba, unit_4d89f1d7a209, unit_8bbb157562b1, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l1_135d58562b_4 = value_4
                _roots.scopes[-1].append(local_t2p_l1_135d58562b_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_6 = _Vector([], 0)
                        local_t2p_l2_2f5406a576_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l2_2f5406a576_6)
                    value_9 = value_8
                local_t2p_l3_4724bf89c3_9 = value_9
                _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l4_683efe3e44_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l4_683efe3e44_10
                            value_13 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 < value_17
                            value_19 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l3_4724bf89c3_9
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l1_135d58562b_4
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l4_683efe3e44_10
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
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = value_21.capacity
                                try:
                                    value_21.cells.append(_Cell(value_31))
                                    value_33 = len(value_21.cells)
                                    value_21.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                                    if value_21.capacity != value_32:
                                        value_21.owner = object()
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
                                value_34 = local_t2p_l4_683efe3e44_10
                                value_35 = value_34 + 1.0
                                local_t2p_l4_683efe3e44_10 = value_35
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
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l1_135d58562b_4
                        value_37 = local_t2p_l3_4724bf89c3_9
                        value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005(state)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005(state)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("hasOwn")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb(state)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("isArray")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _roots.keep(Type_t2p_rt_electron_menu_order_ts_JsMenuIntr_f9391b167e(value_36, value_37, value_38, value_42, value_46))
                        local_t2p_l5_b0cb50bf84_47 = _roots.bind(_Cell(value_47))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = _roots.keep(local_t2p_l5_b0cb50bf84_47)
                    value_50 = value_49
                _roots.operands[0].append(value_50)
                return value_50
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03 = False
def fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03"
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03 = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("isArray")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6_67104717c4_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_7, value_11)
                value_13 = not (value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: Electron menu ordering requires its original Array.isArray")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_14)
                        _stmt_stack[-1].append(value_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l8_73d7c64049_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l8_73d7c64049_15
                            value_18 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d.get()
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
                                value_25 = local_t2p_l6_67104717c4_0.get()
                                _stmt_stack[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d.get()
                                _stmt_stack[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l8_73d7c64049_15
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
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l6_67104717c4_0.get()
                                _stmt_stack[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                                _stmt_stack[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l8_73d7c64049_15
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
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_37, value_46)
                                value_48 = not (value_47)
                                if value_48:
                                    with _roots.heap.statement_context:
                                        value_49 = _Cell("t2p: Electron menu ordering requires its original array intrinsics")
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_49)
                                        _stmt_stack[-1].append(value_50)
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
                                value_51 = local_t2p_l7_cf2c831fd4_1.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = value_51.tag
                                value_53 = value_52 == 7
                                value_54 = value_53
                                if value_53:
                                    value_55 = local_t2p_l7_cf2c831fd4_1.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d.get()
                                    _stmt_stack[-1].append(value_57)
                                    if value_57 is None:
                                        raise PortableFault(1, None)
                                    value_58 = value_57.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = local_t2p_l8_73d7c64049_15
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
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_56, value_63)
                                    value_54 = value_64
                                if value_54:
                                    with _roots.heap.statement_context:
                                        value_65 = _Cell("t2p: Electron menu ordering with own array method overrides needs admission")
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_65)
                                        _stmt_stack[-1].append(value_66)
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
                                value_67 = local_t2p_l8_73d7c64049_15
                                value_68 = value_67 + 1.0
                                local_t2p_l8_73d7c64049_15 = value_68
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
                value_69 = local_t2p_l6_67104717c4_0.get()
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("hasOwn")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l6_67104717c4_0.get()
                _stmt_stack[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = (value_77._fields[3].get() if value_77._addressed & (1 << 3) else value_77._fields[3])
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_75, value_79)
                value_81 = not (value_80)
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_82 = _Cell("t2p: Electron menu ordering requires its original Object.hasOwn")
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_82)
                        _stmt_stack[-1].append(value_83)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80 = False
def fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80"
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80, unit_232313f05355, unit_ac73ed8aef22, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80 = True
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l11_3de17e38ad_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_9 = local_t2p_l11_3de17e38ad_5.get()
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(0.0)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_10, value_11)
                            local_t2p_l12_ce5cecb714_12 = value_12
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_14 = local_t2p_l12_ce5cecb714_12
                                    value_15 = value_14 >= 0.0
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
                                        value_17 = local_t2p_l10_bfb1783f2d_1.get()
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = local_t2p_l11_3de17e38ad_5.get()
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l12_ce5cecb714_12
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_19, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        if value_17 is None:
                                            raise PortableFault(1, None)
                                        value_23 = value_17.invoke(value_22)
                                        if value_23:
                                            def value_24():
                                                nonlocal local_t2p_l12_ce5cecb714_12
                                                with _roots.heap.statement_context:
                                                    value_25 = local_t2p_l11_3de17e38ad_5.get()
                                                    _stmt_stack[-1].append(value_25)
                                                    value_26 = _Cell(value_25)
                                                    _stmt_stack[-1].append(value_26)
                                                    value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_26)
                                                with _roots.heap.statement_context:
                                                    raise _Return(True)
                                            value_24()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_28 = local_t2p_l11_3de17e38ad_5.get()
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = local_t2p_l12_ce5cecb714_12
                                        value_31 = value_30 + 1.0
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_29, value_32)
                                        local_t2p_l12_ce5cecb714_12 = value_33
                                    except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_8:
                        if value_8.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l13_7c5e0b83ce_33 = _roots.bind(_Cell(value_8.value))
                                _stmt_stack.append([])
                                try:
                                    value_35 = None
                                    try:
                                        try:
                                            def value_37():
                                                _stmt_stack.append([])
                                                try:
                                                    value_38 = local_t2p_l11_3de17e38ad_5.get()
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = _Cell(value_38)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_39)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_37()
                                        except _Thrown as value_36:
                                            if value_36.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l14_1e0578a88a_40 = _roots.bind(_Cell(value_36.value))
                                            else:
                                                raise
                                    except BaseException as value_36:
                                        value_35 = value_36
                                    if not isinstance(value_35, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_35):
                                                pass
                                        except BaseException as value_36:
                                            value_35 = value_36
                                    if value_35 is not None:
                                        raise value_35
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_42 = local_t2p_l13_7c5e0b83ce_33.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_43)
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
                            raise
                except BaseException as value_8:
                    value_7 = value_8
                if not isinstance(value_7, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_7):
                            pass
                    except BaseException as value_8:
                        value_7 = value_8
                if value_7 is not None:
                    raise value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a"
    with state._heap.frame(state, (local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l15_c11a0aeb31_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l16_0ee134e0ea_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = value_8.clone() if value_8 is not None else None
                        value_10 = _Cell(value_9)
                        return value_7(value_10)
                    return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe), (state, capture0,))
                value_11 = _roots.keep(value_7(value_6))
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80(state, value_4, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c = False
def fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c(state, local_t2p_l17_abcbcd630c_0):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c"
    global _linked_fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c = True
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l18_8601e4b9fd_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l18_8601e4b9fd_2)
                    value_5 = value_4
                local_t2p_l19_4c1a73dcb3_5 = value_5
                _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("length")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_11)
                local_t2p_l20_414de710bd_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l21_5df930dc86_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_15 = local_t2p_l21_5df930dc86_13
                            value_16 = local_t2p_l20_414de710bd_12
                            value_17 = value_15 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l17_abcbcd630c_0.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                with _roots.heap.scope_context:
                                    try:
                                        value_21 = local_t2p_l21_5df930dc86_13
                                        local_t2p_l22_ac72df1520_21 = value_21
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_23 = local_t2p_l22_ac72df1520_21
                                    value_24 = value_23 == 0.0
                                    if value_24:
                                        value_25 = "0"
                                    else:
                                        value_26 = local_t2p_l22_ac72df1520_21
                                        value_27 = _roots.keep(_t2p_float_text(value_26, 64, "Decimal"))
                                        value_25 = value_27
                                    value_28 = _roots.keep(value_25)
                                value_29 = "" + value_28
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_20, value_30)
                                if value_31:
                                    with _roots.heap.statement_context:
                                        value_32 = local_t2p_l19_4c1a73dcb3_5
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l17_abcbcd630c_0.get()
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l21_5df930dc86_13
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_35, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = value_33.capacity
                                        try:
                                            value_33.cells.append(_Cell(value_38))
                                            value_40 = len(value_33.cells)
                                            value_33.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                                            if value_33.capacity != value_39:
                                                value_33.owner = object()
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
                                value_41 = local_t2p_l21_5df930dc86_13
                                value_42 = value_41 + 1.0
                                local_t2p_l21_5df930dc86_13 = value_42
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
                value_43 = local_t2p_l19_4c1a73dcb3_5
                _roots.operands[0].append(value_43)
                return value_43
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

_linked_fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0 = False
def fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0(state, local_t2p_l23_70c7383ef8_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0"
    global _linked_fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0 = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l23_70c7383ef8_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("type")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("separator")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_6, value_9)
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l23_70c7383ef8_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell("before")
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                    value_18 = not (value_17)
                    value_11 = value_18
                value_19 = value_11
                if value_11:
                    value_20 = local_t2p_l23_70c7383ef8_0.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell("after")
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_24)
                    value_26 = not (value_25)
                    value_19 = value_26
                value_27 = value_19
                if value_19:
                    value_28 = local_t2p_l23_70c7383ef8_0.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell("beforeGroupContaining")
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_32)
                    value_34 = not (value_33)
                    value_27 = value_34
                value_35 = value_27
                if value_27:
                    value_36 = local_t2p_l23_70c7383ef8_0.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell("afterGroupContaining")
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                    value_42 = not (value_41)
                    value_35 = value_42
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

_linked_fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da = False
def fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2) -> float:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da"
    global _linked_fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da, unit_232313f05355, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da = True
    with state._heap.frame(state, (local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l27_bbe1d21ecf_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l27_bbe1d21ecf_3
                            value_6 = local_t2p_l24_80c640f929_0.get()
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
                            with _roots.heap.statement_context:
                                value_13 = local_t2p_l27_bbe1d21ecf_3
                                value_14 = local_t2p_l26_3953cfda15_2.get()
                                value_15 = value_13 != value_14
                                if value_15:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_16 = local_t2p_l24_80c640f929_0.get()
                                            if value_16 is None:
                                                raise PortableFault(1, None)
                                            value_17 = value_16.get()
                                            value_18 = local_t2p_l27_bbe1d21ecf_3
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
                                            local_t2p_l28_fa5f01525c_21 = _roots.bind(_Cell(value_21))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            def value_23():
                                                nonlocal local_t2p_l27_bbe1d21ecf_3
                                                try:
                                                    local_t2p_l29_4c5d1997b2_23 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_25 = local_t2p_l29_4c5d1997b2_23
                                                            value_26 = local_t2p_l28_fa5f01525c_21.get()
                                                            if value_26 is None:
                                                                raise PortableFault(1, None)
                                                            value_27 = value_26.get()
                                                            value_28 = len(value_27.cells)
                                                            value_29 = int(value_28) & ((1 << 64) - 1)
                                                            value_30 = float(value_29)
                                                            value_31 = value_25 < value_30
                                                            value_32 = value_31
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_32:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_33 = local_t2p_l28_fa5f01525c_21.get()
                                                                _stmt_stack[-1].append(value_33)
                                                                if value_33 is None:
                                                                    raise PortableFault(1, None)
                                                                value_34 = value_33.get()
                                                                _stmt_stack[-1].append(value_34)
                                                                value_35 = local_t2p_l29_4c5d1997b2_23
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
                                                                _stmt_stack[-1].append(value_38)
                                                                value_39 = _Cell(value_38)
                                                                _stmt_stack[-1].append(value_39)
                                                                value_40 = _Cell("id")
                                                                _stmt_stack[-1].append(value_40)
                                                                value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                                                                _stmt_stack[-1].append(value_41)
                                                                value_42 = _Cell(value_41)
                                                                _stmt_stack[-1].append(value_42)
                                                                value_43 = local_t2p_l25_e68f9c066f_1.get()
                                                                _stmt_stack[-1].append(value_43)
                                                                value_44 = _Cell(value_43)
                                                                _stmt_stack[-1].append(value_44)
                                                                value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_42, value_44)
                                                                if value_45:
                                                                    with _roots.heap.statement_context:
                                                                        value_46 = local_t2p_l27_bbe1d21ecf_3
                                                                        return (value_46,)
                                                                else:
                                                                    pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_47 = local_t2p_l29_4c5d1997b2_23
                                                                value_48 = value_47 + 1.0
                                                                local_t2p_l29_4c5d1997b2_23 = value_48
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            _forwarded = value_23()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_49 = local_t2p_l27_bbe1d21ecf_3
                                value_50 = value_49 + 1.0
                                local_t2p_l27_bbe1d21ecf_3 = value_50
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
                value_51 = -(1.0)
                return value_51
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

_linked_fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb = False
def fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb"
    global _linked_fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb, unit_232313f05355
    if not _linked_fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb = True
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l30_f4b3324412_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l31_c45a39a612_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_4, value_6)
                if value_7:
                    try:
                        return True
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
                value_8 = local_t2p_l30_f4b3324412_0.get()
                value_9 = value_8.tag
                value_10 = value_9 == 3
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l31_c45a39a612_1.get()
                    value_13 = value_12.tag
                    value_14 = value_13 == 3
                    value_11 = value_14
                value_15 = value_11
                if value_11:
                    value_16 = local_t2p_l30_f4b3324412_0.get()
                    if value_16.tag != 3:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    value_18 = local_t2p_l30_f4b3324412_0.get()
                    if value_18.tag != 3:
                        raise PortableFault(1, None)
                    value_19 = value_18._read(0)
                    value_20 = value_17 != value_19
                    value_15 = value_20
                value_21 = value_15
                if value_15:
                    value_22 = local_t2p_l31_c45a39a612_1.get()
                    if value_22.tag != 3:
                        raise PortableFault(1, None)
                    value_23 = value_22._read(0)
                    value_24 = local_t2p_l31_c45a39a612_1.get()
                    if value_24.tag != 3:
                        raise PortableFault(1, None)
                    value_25 = value_24._read(0)
                    value_26 = value_23 != value_25
                    value_21 = value_26
                return value_21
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

def fn_t2p_rt_electron_menu_order_ts_visit_3048_dfaad2ac97(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_visit_3048_dfaad2ac97"
    with state._heap.frame(state, (local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l34_ff37ecc8ca_2.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l32_adacdc6612_0.get()
                value_8 = value_7
                if math.isnan(value_8):
                    value_8 = 0
                elif math.isinf(value_8):
                    value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
                else:
                    value_8 = int(value_8)
                value_9 = int(value_8) & ((1 << 64) - 1)
                if value_9 < 0 or value_9 >= len(value_6.cells):
                    raise PortableFault(1, None)
                value_10 = value_6.cells[value_9].get()
                if value_10:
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
                value_11 = None
                try:
                    value_13 = local_t2p_l34_ff37ecc8ca_2.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = local_t2p_l32_adacdc6612_0.get()
                value_17 = value_16
                if math.isnan(value_17):
                    value_17 = 0
                elif math.isinf(value_17):
                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                else:
                    value_17 = int(value_17)
                value_18 = int(value_17) & ((1 << 64) - 1)
                if value_11 is not None:
                    raise value_11
                if value_18 < 0 or value_18 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_12.cells[value_18].value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = local_t2p_l33_2273933e52_1.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = local_t2p_l32_adacdc6612_0.get()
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
                local_t2p_l36_817f2a98e4_24 = value_24
                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_24)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l37_91a9f6584d_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_27 = local_t2p_l37_91a9f6584d_25
                            value_28 = local_t2p_l36_817f2a98e4_24
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_27 < value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l36_817f2a98e4_24
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l37_91a9f6584d_25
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
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l33_2273933e52_1.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l34_ff37ecc8ca_2.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l35_b2aa569bbd_3.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = fn_t2p_rt_electron_menu_order_ts_visit_3048_dfaad2ac97(state, value_41, value_43, value_45, value_47)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_49 = local_t2p_l37_91a9f6584d_25
                                value_50 = value_49 + 1.0
                                local_t2p_l37_91a9f6584d_25 = value_50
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
                value_51 = local_t2p_l35_b2aa569bbd_3.get()
                _stmt_stack[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l32_adacdc6612_0.get()
                value_54 = value_52.capacity
                try:
                    value_52.cells.append(_Cell(value_53))
                    value_55 = len(value_52.cells)
                    value_52.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                    if value_52.capacity != value_54:
                        value_52.owner = object()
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

def fn_t2p_rt_electron_menu_order_ts_topologica_9781b6ba0d(state, local_t2p_l38_1ba6fabe56_0):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_topologica_9781b6ba0d"
    with state._heap.frame(state, (local_t2p_l38_1ba6fabe56_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l39_f5e4bdac94_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l39_f5e4bdac94_2)
                    value_5 = value_4
                local_t2p_l40_8779ef86a9_5 = value_5
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l41_2e65edf862_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l41_2e65edf862_7)
                    value_10 = value_9
                local_t2p_l42_cf6373f4d7_10 = value_10
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l43_afdf41e8b9_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l43_afdf41e8b9_11
                            value_14 = local_t2p_l38_1ba6fabe56_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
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
                                value_21 = local_t2p_l40_8779ef86a9_5
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = value_22.capacity
                                try:
                                    value_22.cells.append(_Cell(False))
                                    value_24 = len(value_22.cells)
                                    value_22.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                                    if value_22.capacity != value_23:
                                        value_22.owner = object()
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
                                value_25 = local_t2p_l43_afdf41e8b9_11
                                value_26 = value_25 + 1.0
                                local_t2p_l43_afdf41e8b9_11 = value_26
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
                    local_t2p_l44_98e87f3811_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_28 = local_t2p_l44_98e87f3811_26
                            value_29 = local_t2p_l38_1ba6fabe56_0.get()
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = len(value_30.cells)
                            value_32 = int(value_31) & ((1 << 64) - 1)
                            value_33 = float(value_32)
                            value_34 = value_28 < value_33
                            value_35 = value_34
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_35:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_36 = local_t2p_l44_98e87f3811_26
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l38_1ba6fabe56_0.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l40_8779ef86a9_5
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l42_cf6373f4d7_10
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = fn_t2p_rt_electron_menu_order_ts_visit_3048_dfaad2ac97(state, value_37, value_39, value_41, value_43)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_45 = local_t2p_l44_98e87f3811_26
                                value_46 = value_45 + 1.0
                                local_t2p_l44_98e87f3811_26 = value_46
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
                value_47 = local_t2p_l42_cf6373f4d7_10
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

_linked_fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476 = False
def fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476(state, local_t2p_l45_43479e4ff3_0):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476"
    global _linked_fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476 = True
    with state._heap.frame(state, (local_t2p_l45_43479e4ff3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l46_1d7e83e9bb_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l46_1d7e83e9bb_2)
                    value_5 = value_4
                local_t2p_l47_e24738c294_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l48_6e13c3f6c3_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l48_6e13c3f6c3_7)
                    value_10 = value_9
                local_t2p_l49_dfa465f779_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l50_a93244f920_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l50_a93244f920_11
                            value_14 = local_t2p_l45_43479e4ff3_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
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
                                value_21 = local_t2p_l47_e24738c294_5.get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l45_43479e4ff3_0.get()
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l50_a93244f920_11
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
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell("id")
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = value_22.capacity
                                try:
                                    value_22.cells.append(_Cell(value_31))
                                    value_33 = len(value_22.cells)
                                    value_22.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                                    if value_22.capacity != value_32:
                                        value_22.owner = object()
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
                                value_34 = local_t2p_l49_dfa465f779_10.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                with _roots.heap.scope_context:
                                    try:
                                        value_36 = _Vector([], 0)
                                        local_t2p_l51_495981ac44_36 = _roots.bind(_Cell(value_36))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_38 = _roots.keep(local_t2p_l51_495981ac44_36)
                                    value_39 = value_38
                                value_40 = value_35.capacity
                                try:
                                    value_35.cells.append(_Cell(value_39))
                                    value_41 = len(value_35.cells)
                                    value_35.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                                    if value_35.capacity != value_40:
                                        value_35.owner = object()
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
                                value_42 = local_t2p_l50_a93244f920_11
                                value_43 = value_42 + 1.0
                                local_t2p_l50_a93244f920_11 = value_43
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l52_4223434bf1_43 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_45 = local_t2p_l52_4223434bf1_43
                            value_46 = local_t2p_l45_43479e4ff3_0.get()
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            value_48 = len(value_47.cells)
                            value_49 = int(value_48) & ((1 << 64) - 1)
                            value_50 = float(value_49)
                            value_51 = value_45 < value_50
                            value_52 = value_51
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_52:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_53 = local_t2p_l45_43479e4ff3_0.get()
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    value_55 = local_t2p_l52_4223434bf1_43
                                    value_56 = value_55
                                    if math.isnan(value_56):
                                        value_56 = 0
                                    elif math.isinf(value_56):
                                        value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                    else:
                                        value_56 = int(value_56)
                                    value_57 = int(value_56) & ((1 << 64) - 1)
                                    if value_57 < 0 or value_57 >= len(value_54.cells):
                                        raise PortableFault(1, None)
                                    value_58 = value_54.cells[value_57].get()
                                    local_t2p_l53_5fc9cb59f5_58 = _roots.bind(_Cell(value_58))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_60 = local_t2p_l52_4223434bf1_43
                                    local_t2p_l54_0591951947_60 = value_60
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_62 = local_t2p_l53_5fc9cb59f5_58.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell("before")
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_66)
                                    if value_67:
                                        def value_68():
                                            nonlocal local_t2p_l52_4223434bf1_43, local_t2p_l54_0591951947_60
                                            with _roots.heap.statement_context:
                                                value_69 = local_t2p_l53_5fc9cb59f5_58.get()
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = _Cell(value_69)
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = _Cell("before")
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = local_t2p_l47_e24738c294_5.get()
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = local_t2p_l49_dfa465f779_10.get()
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = _Cell(value_76)
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = local_t2p_l54_0591951947_60
                                                value_79 = _Cell(value_78)
                                                _stmt_stack[-1].append(value_79)
                                                def value_80(capture0, capture1, capture2):
                                                    def invoke(argument3):
                                                        return fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2(state, capture0, capture1, capture2, _Cell(argument3))
                                                    def clone():
                                                        value_81 = capture0.get()
                                                        value_82 = _Cell(value_81)
                                                        value_83 = capture1.get()
                                                        value_84 = _Cell(value_83)
                                                        value_85 = capture2.get()
                                                        value_86 = _Cell(value_85)
                                                        return value_80(value_82, value_84, value_86)
                                                    return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2), (state, capture0, capture1, capture2,))
                                                value_87 = _roots.keep(value_80(value_75, value_77, value_79))
                                                value_88 = _Cell(value_87)
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_73, value_88)
                                        value_68()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_90 = local_t2p_l53_5fc9cb59f5_58.get()
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("after")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_91, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_94)
                                    if value_95:
                                        def value_96():
                                            nonlocal local_t2p_l52_4223434bf1_43, local_t2p_l54_0591951947_60
                                            with _roots.heap.statement_context:
                                                value_97 = local_t2p_l53_5fc9cb59f5_58.get()
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = _Cell(value_97)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = _Cell("after")
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_98, value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = _Cell(value_100)
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = local_t2p_l47_e24738c294_5.get()
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = _Cell(value_102)
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = local_t2p_l49_dfa465f779_10.get()
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = _Cell(value_104)
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = local_t2p_l54_0591951947_60
                                                value_107 = _Cell(value_106)
                                                _stmt_stack[-1].append(value_107)
                                                def value_108(capture0, capture1, capture2):
                                                    def invoke(argument3):
                                                        return fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470(state, capture0, capture1, capture2, _Cell(argument3))
                                                    def clone():
                                                        value_109 = capture0.get()
                                                        value_110 = _Cell(value_109)
                                                        value_111 = capture1.get()
                                                        value_112 = _Cell(value_111)
                                                        value_113 = capture2.get()
                                                        value_114 = _Cell(value_113)
                                                        return value_108(value_110, value_112, value_114)
                                                    return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470), (state, capture0, capture1, capture2,))
                                                value_115 = _roots.keep(value_108(value_103, value_105, value_107))
                                                value_116 = _Cell(value_115)
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_101, value_116)
                                        value_96()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_118 = local_t2p_l52_4223434bf1_43
                                value_119 = value_118 + 1.0
                                local_t2p_l52_4223434bf1_43 = value_119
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
                value_120 = local_t2p_l49_dfa465f779_10.get()
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = fn_t2p_rt_electron_menu_order_ts_topologica_9781b6ba0d(state, value_121)
                _stmt_stack[-1].append(value_122)
                local_t2p_l55_88de113ff7_122 = value_122
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_122)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_124 = _Vector([], 0)
                        local_t2p_l56_3eec12e389_124 = _roots.bind(_Cell(value_124))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_126 = _roots.keep(local_t2p_l56_3eec12e389_124)
                    value_127 = value_126
                local_t2p_l57_b6d032597d_127 = value_127
                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_127)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l58_6c79e4146d_128 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_130 = local_t2p_l58_6c79e4146d_128
                            value_131 = local_t2p_l55_88de113ff7_122
                            if value_131 is None:
                                raise PortableFault(1, None)
                            value_132 = value_131.get()
                            value_133 = len(value_132.cells)
                            value_134 = int(value_133) & ((1 << 64) - 1)
                            value_135 = float(value_134)
                            value_136 = value_130 < value_135
                            value_137 = value_136
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_137:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_138 = local_t2p_l57_b6d032597d_127
                                if value_138 is None:
                                    raise PortableFault(1, None)
                                value_139 = value_138.get()
                                _stmt_stack[-1].append(value_139)
                                value_140 = local_t2p_l45_43479e4ff3_0.get()
                                _stmt_stack[-1].append(value_140)
                                if value_140 is None:
                                    raise PortableFault(1, None)
                                value_141 = value_140.get()
                                _stmt_stack[-1].append(value_141)
                                value_142 = local_t2p_l55_88de113ff7_122
                                if value_142 is None:
                                    raise PortableFault(1, None)
                                value_143 = value_142.get()
                                _stmt_stack[-1].append(value_143)
                                value_144 = local_t2p_l58_6c79e4146d_128
                                value_145 = value_144
                                if math.isnan(value_145):
                                    value_145 = 0
                                elif math.isinf(value_145):
                                    value_145 = ((1 << 64) - 1) if value_145 > 0 else 0
                                else:
                                    value_145 = int(value_145)
                                value_146 = int(value_145) & ((1 << 64) - 1)
                                if value_146 < 0 or value_146 >= len(value_143.cells):
                                    raise PortableFault(1, None)
                                value_147 = value_143.cells[value_146].get()
                                value_148 = value_147
                                if math.isnan(value_148):
                                    value_148 = 0
                                elif math.isinf(value_148):
                                    value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                                else:
                                    value_148 = int(value_148)
                                value_149 = int(value_148) & ((1 << 64) - 1)
                                if value_149 < 0 or value_149 >= len(value_141.cells):
                                    raise PortableFault(1, None)
                                value_150 = value_141.cells[value_149].get()
                                _stmt_stack[-1].append(value_150)
                                value_151 = value_139.capacity
                                try:
                                    value_139.cells.append(_Cell(value_150))
                                    value_152 = len(value_139.cells)
                                    value_139.capacity = value_151 if value_152 <= value_151 else max(value_152, max(1, value_151 * 2))
                                    if value_139.capacity != value_151:
                                        value_139.owner = object()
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
                                value_153 = local_t2p_l58_6c79e4146d_128
                                value_154 = value_153 + 1.0
                                local_t2p_l58_6c79e4146d_128 = value_154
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
                value_155 = local_t2p_l57_b6d032597d_127
                _roots.operands[0].append(value_155)
                return value_155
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

_linked_fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a = False
def fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a(state, local_t2p_l59_1390630493_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a"
    global _linked_fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a, unit_73e301235121, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a = True
    with state._heap.frame(state, (local_t2p_l59_1390630493_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l60_9f8a8b22eb_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l60_9f8a8b22eb_1
                            value_4 = local_t2p_l59_1390630493_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_11 = local_t2p_l59_1390630493_0.get()
                                    if value_11 is None:
                                        raise PortableFault(1, None)
                                    value_12 = value_11.get()
                                    value_13 = local_t2p_l60_9f8a8b22eb_1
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
                                    local_t2p_l61_2f58a2b6a6_16 = _roots.bind(_Cell(value_16))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l62_b3013a9588_17 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_19 = local_t2p_l62_b3013a9588_17
                                                value_20 = local_t2p_l61_2f58a2b6a6_16.get()
                                                if value_20 is None:
                                                    raise PortableFault(1, None)
                                                value_21 = value_20.get()
                                                value_22 = len(value_21.cells)
                                                value_23 = int(value_22) & ((1 << 64) - 1)
                                                value_24 = float(value_23)
                                                value_25 = value_19 < value_24
                                                value_26 = value_25
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_26:
                                                break
                                            try:
                                                def value_27():
                                                    nonlocal local_t2p_l60_9f8a8b22eb_1, local_t2p_l62_b3013a9588_17
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_28 = local_t2p_l61_2f58a2b6a6_16.get()
                                                            if value_28 is None:
                                                                raise PortableFault(1, None)
                                                            value_29 = value_28.get()
                                                            value_30 = local_t2p_l62_b3013a9588_17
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
                                                            local_t2p_l63_db453540ac_33 = value_33
                                                            _roots.scopes[-1].append(local_t2p_l63_db453540ac_33)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_35 = _Vector([], 0)
                                                                    local_t2p_l64_adcd6ff785_35 = _roots.bind(_Cell(value_35))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_37 = _roots.keep(local_t2p_l64_adcd6ff785_35)
                                                                value_38 = value_37
                                                            local_t2p_l65_f9c133897b_38 = value_38
                                                            _roots.scopes[-1].append(local_t2p_l65_f9c133897b_38)
                                                        with _roots.heap.statement_context:
                                                            value_40 = local_t2p_l63_db453540ac_33
                                                            value_41 = _Cell(value_40)
                                                            _stmt_stack[-1].append(value_41)
                                                            value_42 = _Cell("before")
                                                            _stmt_stack[-1].append(value_42)
                                                            value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                                                            _stmt_stack[-1].append(value_43)
                                                            local_t2p_l66_5e235f308e_43 = _roots.bind(_Cell(value_43))
                                                        with _roots.heap.statement_context:
                                                            value_45 = local_t2p_l66_5e235f308e_43.get()
                                                            _stmt_stack[-1].append(value_45)
                                                            value_46 = _Cell(value_45)
                                                            _stmt_stack[-1].append(value_46)
                                                            value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                                                            value_48 = not (value_47)
                                                            if value_48:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_49 = _Vector([], 0)
                                                                            local_t2p_l67_c324e1f797_49 = _roots.bind(_Cell(value_49))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_51 = _roots.keep(local_t2p_l67_c324e1f797_49)
                                                                        value_52 = value_51
                                                                    value_53 = _Cell(value_52)
                                                                    _stmt_stack[-1].append(value_53)
                                                                    value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_53)
                                                                    _stmt_stack[-1].append(value_54)
                                                                    local_t2p_l66_5e235f308e_43.value = value_54
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_55 = local_t2p_l66_5e235f308e_43.get()
                                                            _stmt_stack[-1].append(value_55)
                                                            value_56 = _Cell(value_55)
                                                            _stmt_stack[-1].append(value_56)
                                                            value_57 = local_t2p_l65_f9c133897b_38
                                                            value_58 = _Cell(value_57)
                                                            _stmt_stack[-1].append(value_58)
                                                            def value_59(capture0):
                                                                def invoke(argument1):
                                                                    return fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f(state, capture0, _Cell(argument1))
                                                                def clone():
                                                                    value_60 = capture0.get()
                                                                    value_61 = _Cell(value_60)
                                                                    return value_59(value_61)
                                                                return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f), (state, capture0,))
                                                            value_62 = _roots.keep(value_59(value_58))
                                                            value_63 = _Cell(value_62)
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_56, value_63)
                                                        with _roots.heap.statement_context:
                                                            value_65 = local_t2p_l63_db453540ac_33
                                                            value_66 = _Cell(value_65)
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = _Cell("after")
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                                                            _stmt_stack[-1].append(value_68)
                                                            local_t2p_l68_7c1e8a52bd_68 = _roots.bind(_Cell(value_68))
                                                        with _roots.heap.statement_context:
                                                            value_70 = local_t2p_l68_7c1e8a52bd_68.get()
                                                            _stmt_stack[-1].append(value_70)
                                                            value_71 = _Cell(value_70)
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_71)
                                                            value_73 = not (value_72)
                                                            if value_73:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_74 = _Vector([], 0)
                                                                            local_t2p_l69_b7c6e616fa_74 = _roots.bind(_Cell(value_74))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_76 = _roots.keep(local_t2p_l69_b7c6e616fa_74)
                                                                        value_77 = value_76
                                                                    value_78 = _Cell(value_77)
                                                                    _stmt_stack[-1].append(value_78)
                                                                    value_79 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_78)
                                                                    _stmt_stack[-1].append(value_79)
                                                                    local_t2p_l68_7c1e8a52bd_68.value = value_79
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_80 = local_t2p_l68_7c1e8a52bd_68.get()
                                                            _stmt_stack[-1].append(value_80)
                                                            value_81 = _Cell(value_80)
                                                            _stmt_stack[-1].append(value_81)
                                                            value_82 = local_t2p_l65_f9c133897b_38
                                                            value_83 = _Cell(value_82)
                                                            _stmt_stack[-1].append(value_83)
                                                            def value_84(capture0):
                                                                def invoke(argument1):
                                                                    return fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9(state, capture0, _Cell(argument1))
                                                                def clone():
                                                                    value_85 = capture0.get()
                                                                    value_86 = _Cell(value_85)
                                                                    return value_84(value_86)
                                                                return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9), (state, capture0,))
                                                            value_87 = _roots.keep(value_84(value_83))
                                                            value_88 = _Cell(value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_81, value_88)
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l70_df915044d4_89 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_91 = local_t2p_l70_df915044d4_89
                                                                        value_92 = local_t2p_l65_f9c133897b_38
                                                                        if value_92 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_93 = value_92.get()
                                                                        value_94 = len(value_93.cells)
                                                                        value_95 = int(value_94) & ((1 << 64) - 1)
                                                                        value_96 = float(value_95)
                                                                        value_97 = value_91 < value_96
                                                                        value_98 = value_97
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_98:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_99 = local_t2p_l59_1390630493_0.get()
                                                                            _stmt_stack[-1].append(value_99)
                                                                            value_100 = _Cell(value_99)
                                                                            _stmt_stack[-1].append(value_100)
                                                                            value_101 = local_t2p_l65_f9c133897b_38
                                                                            if value_101 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_102 = value_101.get()
                                                                            _stmt_stack[-1].append(value_102)
                                                                            value_103 = local_t2p_l70_df915044d4_89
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
                                                                            _stmt_stack[-1].append(value_106)
                                                                            value_107 = _Cell(value_106)
                                                                            _stmt_stack[-1].append(value_107)
                                                                            value_108 = local_t2p_l60_9f8a8b22eb_1
                                                                            value_109 = _Cell(value_108)
                                                                            _stmt_stack[-1].append(value_109)
                                                                            value_110 = fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da(state, value_100, value_107, value_109)
                                                                            local_t2p_l71_410ee583b3_110 = value_110
                                                                        with _roots.heap.statement_context:
                                                                            value_112 = local_t2p_l71_410ee583b3_110
                                                                            value_113 = value_112 >= 0.0
                                                                            if value_113:
                                                                                with _roots.heap.statement_context:
                                                                                    try:
                                                                                        local_t2p_l72_8a8b358134_113 = 0.0
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        while True:
                                                                                            try:
                                                                                                value_115 = local_t2p_l72_8a8b358134_113
                                                                                                value_116 = local_t2p_l61_2f58a2b6a6_16.get()
                                                                                                if value_116 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_117 = value_116.get()
                                                                                                value_118 = len(value_117.cells)
                                                                                                value_119 = int(value_118) & ((1 << 64) - 1)
                                                                                                value_120 = float(value_119)
                                                                                                value_121 = value_115 < value_120
                                                                                                value_122 = value_121
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            if not value_122:
                                                                                                break
                                                                                            try:
                                                                                                def value_123():
                                                                                                    nonlocal local_t2p_l60_9f8a8b22eb_1, local_t2p_l62_b3013a9588_17, local_t2p_l70_df915044d4_89, local_t2p_l71_410ee583b3_110, local_t2p_l72_8a8b358134_113
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_124 = local_t2p_l59_1390630493_0.get()
                                                                                                        _stmt_stack[-1].append(value_124)
                                                                                                        if value_124 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_125 = value_124.get()
                                                                                                        _stmt_stack[-1].append(value_125)
                                                                                                        value_126 = local_t2p_l71_410ee583b3_110
                                                                                                        value_127 = value_126
                                                                                                        if math.isnan(value_127):
                                                                                                            value_127 = 0
                                                                                                        elif math.isinf(value_127):
                                                                                                            value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                                                                                                        else:
                                                                                                            value_127 = int(value_127)
                                                                                                        value_128 = int(value_127) & ((1 << 64) - 1)
                                                                                                        if value_128 < 0 or value_128 >= len(value_125.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_129 = value_125.cells[value_128].get()
                                                                                                        _stmt_stack[-1].append(value_129)
                                                                                                        if value_129 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_130 = value_129.get()
                                                                                                        _stmt_stack[-1].append(value_130)
                                                                                                        value_131 = local_t2p_l61_2f58a2b6a6_16.get()
                                                                                                        _stmt_stack[-1].append(value_131)
                                                                                                        if value_131 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_132 = value_131.get()
                                                                                                        _stmt_stack[-1].append(value_132)
                                                                                                        value_133 = local_t2p_l72_8a8b358134_113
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
                                                                                                        _stmt_stack[-1].append(value_136)
                                                                                                        value_137 = value_130.capacity
                                                                                                        try:
                                                                                                            value_130.cells.append(_Cell(value_136))
                                                                                                            value_138 = len(value_130.cells)
                                                                                                            value_130.capacity = value_137 if value_138 <= value_137 else max(value_138, max(1, value_137 * 2))
                                                                                                            if value_130.capacity != value_137:
                                                                                                                value_130.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                                value_123()
                                                                                            except _Continue:
                                                                                                pass
                                                                                            except _Break:
                                                                                                break
                                                                                            try:
                                                                                                def value_139():
                                                                                                    nonlocal local_t2p_l60_9f8a8b22eb_1, local_t2p_l62_b3013a9588_17, local_t2p_l70_df915044d4_89, local_t2p_l71_410ee583b3_110, local_t2p_l72_8a8b358134_113
                                                                                                    try:
                                                                                                        value_140 = local_t2p_l72_8a8b358134_113
                                                                                                        value_141 = value_140 + 1.0
                                                                                                        local_t2p_l72_8a8b358134_113 = value_141
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                value_139()
                                                                                            except _Continue:
                                                                                                continue
                                                                                            except _Break:
                                                                                                break
                                                                                with _roots.heap.statement_context:
                                                                                    try:
                                                                                        value_142 = local_t2p_l60_9f8a8b22eb_1
                                                                                        local_t2p_l73_0c46b7f83c_142 = value_142
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        while True:
                                                                                            try:
                                                                                                value_144 = local_t2p_l73_0c46b7f83c_142
                                                                                                value_145 = value_144 + 1.0
                                                                                                value_146 = local_t2p_l59_1390630493_0.get()
                                                                                                if value_146 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_147 = value_146.get()
                                                                                                value_148 = len(value_147.cells)
                                                                                                value_149 = int(value_148) & ((1 << 64) - 1)
                                                                                                value_150 = float(value_149)
                                                                                                value_151 = value_145 < value_150
                                                                                                value_152 = value_151
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            if not value_152:
                                                                                                break
                                                                                            try:
                                                                                                def value_153():
                                                                                                    nonlocal local_t2p_l60_9f8a8b22eb_1, local_t2p_l62_b3013a9588_17, local_t2p_l70_df915044d4_89, local_t2p_l71_410ee583b3_110, local_t2p_l73_0c46b7f83c_142
                                                                                                    try:
                                                                                                        value_154 = None
                                                                                                        try:
                                                                                                            value_156 = local_t2p_l59_1390630493_0.get()
                                                                                                            if value_156 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_157 = value_156.get()
                                                                                                            value_155 = value_157
                                                                                                        except PortableFault as value_158:
                                                                                                            value_154 = value_158
                                                                                                            value_155 = None
                                                                                                        value_159 = local_t2p_l73_0c46b7f83c_142
                                                                                                        value_160 = value_159
                                                                                                        if math.isnan(value_160):
                                                                                                            value_160 = 0
                                                                                                        elif math.isinf(value_160):
                                                                                                            value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                                                                                                        else:
                                                                                                            value_160 = int(value_160)
                                                                                                        value_161 = int(value_160) & ((1 << 64) - 1)
                                                                                                        value_162 = local_t2p_l59_1390630493_0.get()
                                                                                                        if value_162 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_163 = value_162.get()
                                                                                                        value_164 = local_t2p_l73_0c46b7f83c_142
                                                                                                        value_165 = value_164 + 1.0
                                                                                                        value_166 = value_165
                                                                                                        if math.isnan(value_166):
                                                                                                            value_166 = 0
                                                                                                        elif math.isinf(value_166):
                                                                                                            value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                                                                                                        else:
                                                                                                            value_166 = int(value_166)
                                                                                                        value_167 = int(value_166) & ((1 << 64) - 1)
                                                                                                        if value_167 < 0 or value_167 >= len(value_163.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_168 = value_163.cells[value_167].get()
                                                                                                        if value_154 is not None:
                                                                                                            raise value_154
                                                                                                        if value_161 < 0 or value_161 >= len(value_155.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_155.cells[value_161].value = value_168
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                value_153()
                                                                                            except _Continue:
                                                                                                pass
                                                                                            except _Break:
                                                                                                break
                                                                                            try:
                                                                                                def value_169():
                                                                                                    nonlocal local_t2p_l60_9f8a8b22eb_1, local_t2p_l62_b3013a9588_17, local_t2p_l70_df915044d4_89, local_t2p_l71_410ee583b3_110, local_t2p_l73_0c46b7f83c_142
                                                                                                    try:
                                                                                                        value_170 = local_t2p_l73_0c46b7f83c_142
                                                                                                        value_171 = value_170 + 1.0
                                                                                                        local_t2p_l73_0c46b7f83c_142 = value_171
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                value_169()
                                                                                            except _Continue:
                                                                                                continue
                                                                                            except _Break:
                                                                                                break
                                                                                with _roots.heap.statement_context:
                                                                                    value_172 = local_t2p_l59_1390630493_0.get()
                                                                                    _stmt_stack[-1].append(value_172)
                                                                                    if value_172 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_173 = value_172.get()
                                                                                    _stmt_stack[-1].append(value_173)
                                                                                    value_174 = len(value_173.cells)
                                                                                    value_175 = int(value_174) & ((1 << 64) - 1)
                                                                                    value_176 = value_175 > 0
                                                                                    if value_176:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_177 = local_t2p_l59_1390630493_0.get()
                                                                                            _stmt_stack[-1].append(value_177)
                                                                                            value_178 = local_t2p_l59_1390630493_0.get()
                                                                                            _stmt_stack[-1].append(value_178)
                                                                                            if value_178 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_179 = value_178.get()
                                                                                            _stmt_stack[-1].append(value_179)
                                                                                            value_180 = len(value_179.cells)
                                                                                            value_181 = int(value_180) & ((1 << 64) - 1)
                                                                                            value_182 = value_181 - 1
                                                                                            value_183 = int(value_182) & ((1 << 64) - 1)
                                                                                            if value_177 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_184 = value_177.get()
                                                                                            _stmt_stack[-1].append(value_184)
                                                                                            if value_183 < 0 or value_183 > len(value_184.cells):
                                                                                                raise PortableFault(1, None)
                                                                                            for value_185 in value_184.cells[value_183:]:
                                                                                                value_185.clear()
                                                                                            del value_184.cells[value_183:]
                                                                                    else:
                                                                                        pass
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Return(True)
                                                                            else:
                                                                                pass
                                                                    except _Continue:
                                                                        pass
                                                                    except _Break:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_186 = local_t2p_l70_df915044d4_89
                                                                            value_187 = value_186 + 1.0
                                                                            local_t2p_l70_df915044d4_89 = value_187
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    except _Continue:
                                                                        continue
                                                                    except _Break:
                                                                        break
                                                value_27()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_188():
                                                    nonlocal local_t2p_l60_9f8a8b22eb_1, local_t2p_l62_b3013a9588_17
                                                    try:
                                                        value_189 = local_t2p_l62_b3013a9588_17
                                                        value_190 = value_189 + 1.0
                                                        local_t2p_l62_b3013a9588_17 = value_190
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_188()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_191 = local_t2p_l60_9f8a8b22eb_1
                                value_192 = value_191 + 1.0
                                local_t2p_l60_9f8a8b22eb_1 = value_192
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

_linked_fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3 = False
def fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3(state, local_t2p_l74_dfd2936577_0):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3"
    global _linked_fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3 = True
    with state._heap.frame(state, (local_t2p_l74_dfd2936577_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l75_8904cfc5f1_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l75_8904cfc5f1_2)
                    value_5 = value_4
                local_t2p_l76_7abea40ec6_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l77_93acd82ba8_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l77_93acd82ba8_6
                            value_9 = local_t2p_l74_dfd2936577_0.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_8 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l76_7abea40ec6_5.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                with _roots.heap.scope_context:
                                    try:
                                        value_18 = _Vector([], 0)
                                        local_t2p_l78_74f2c69a00_18 = _roots.bind(_Cell(value_18))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_20 = _roots.keep(local_t2p_l78_74f2c69a00_18)
                                    value_21 = value_20
                                value_22 = value_17.capacity
                                try:
                                    value_17.cells.append(_Cell(value_21))
                                    value_23 = len(value_17.cells)
                                    value_17.capacity = value_22 if value_23 <= value_22 else max(value_23, max(1, value_22 * 2))
                                    if value_17.capacity != value_22:
                                        value_17.owner = object()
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
                                value_24 = local_t2p_l77_93acd82ba8_6
                                value_25 = value_24 + 1.0
                                local_t2p_l77_93acd82ba8_6 = value_25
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l79_e582939d8a_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l79_e582939d8a_25
                            value_28 = local_t2p_l74_dfd2936577_0.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_27 < value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_35 = local_t2p_l74_dfd2936577_0.get()
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    value_37 = local_t2p_l79_e582939d8a_25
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
                                    local_t2p_l80_57d75c6e32_40 = _roots.bind(_Cell(value_40))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_42 = local_t2p_l79_e582939d8a_25
                                    local_t2p_l81_ac80d6242e_42 = value_42
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l82_620cd159b2_43 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l83_8862fa430a_44 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_46 = local_t2p_l83_8862fa430a_44
                                                value_47 = local_t2p_l80_57d75c6e32_40.get()
                                                if value_47 is None:
                                                    raise PortableFault(1, None)
                                                value_48 = value_47.get()
                                                value_49 = len(value_48.cells)
                                                value_50 = int(value_49) & ((1 << 64) - 1)
                                                value_51 = float(value_50)
                                                value_52 = value_46 < value_51
                                                value_53 = value_52
                                                if value_52:
                                                    value_54 = local_t2p_l82_620cd159b2_43
                                                    value_55 = not (value_54)
                                                    value_53 = value_55
                                                value_56 = value_53
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_56:
                                                break
                                            try:
                                                def value_57():
                                                    nonlocal local_t2p_l79_e582939d8a_25, local_t2p_l81_ac80d6242e_42, local_t2p_l82_620cd159b2_43, local_t2p_l83_8862fa430a_44
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_58 = local_t2p_l80_57d75c6e32_40.get()
                                                            if value_58 is None:
                                                                raise PortableFault(1, None)
                                                            value_59 = value_58.get()
                                                            value_60 = local_t2p_l83_8862fa430a_44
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
                                                            local_t2p_l84_b80febd6a6_63 = value_63
                                                            _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_63)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_65 = local_t2p_l84_b80febd6a6_63
                                                            value_66 = _Cell(value_65)
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = _Cell("beforeGroupContaining")
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                                                            _stmt_stack[-1].append(value_68)
                                                            value_69 = _Cell(value_68)
                                                            _stmt_stack[-1].append(value_69)
                                                            value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_69)
                                                            if value_70:
                                                                with _roots.heap.statement_context:
                                                                    value_71 = local_t2p_l84_b80febd6a6_63
                                                                    value_72 = _Cell(value_71)
                                                                    _stmt_stack[-1].append(value_72)
                                                                    value_73 = _Cell("beforeGroupContaining")
                                                                    _stmt_stack[-1].append(value_73)
                                                                    value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                                                                    _stmt_stack[-1].append(value_74)
                                                                    value_75 = _Cell(value_74)
                                                                    _stmt_stack[-1].append(value_75)
                                                                    value_76 = local_t2p_l74_dfd2936577_0.get()
                                                                    _stmt_stack[-1].append(value_76)
                                                                    value_77 = _Cell(value_76)
                                                                    _stmt_stack[-1].append(value_77)
                                                                    value_78 = local_t2p_l76_7abea40ec6_5.get()
                                                                    _stmt_stack[-1].append(value_78)
                                                                    value_79 = _Cell(value_78)
                                                                    _stmt_stack[-1].append(value_79)
                                                                    value_80 = local_t2p_l81_ac80d6242e_42
                                                                    value_81 = _Cell(value_80)
                                                                    _stmt_stack[-1].append(value_81)
                                                                    def value_82(capture0, capture1, capture2):
                                                                        def invoke(argument3):
                                                                            return fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868(state, capture0, capture1, capture2, _Cell(argument3))
                                                                        def clone():
                                                                            value_83 = capture0.get()
                                                                            value_84 = _Cell(value_83)
                                                                            value_85 = capture1.get()
                                                                            value_86 = _Cell(value_85)
                                                                            value_87 = capture2.get()
                                                                            value_88 = _Cell(value_87)
                                                                            return value_82(value_84, value_86, value_88)
                                                                        return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868), (state, capture0, capture1, capture2,))
                                                                    value_89 = _roots.keep(value_82(value_77, value_79, value_81))
                                                                    value_90 = _Cell(value_89)
                                                                    _stmt_stack[-1].append(value_90)
                                                                    value_91 = fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80(state, value_75, value_90)
                                                                    local_t2p_l82_620cd159b2_43 = value_91
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_92 = local_t2p_l82_620cd159b2_43
                                                            value_93 = not (value_92)
                                                            value_94 = value_93
                                                            if value_93:
                                                                value_95 = local_t2p_l84_b80febd6a6_63
                                                                value_96 = _Cell(value_95)
                                                                _stmt_stack[-1].append(value_96)
                                                                value_97 = _Cell("afterGroupContaining")
                                                                _stmt_stack[-1].append(value_97)
                                                                value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_96, value_97)
                                                                _stmt_stack[-1].append(value_98)
                                                                value_99 = _Cell(value_98)
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_99)
                                                                value_94 = value_100
                                                            if value_94:
                                                                with _roots.heap.statement_context:
                                                                    value_101 = local_t2p_l84_b80febd6a6_63
                                                                    value_102 = _Cell(value_101)
                                                                    _stmt_stack[-1].append(value_102)
                                                                    value_103 = _Cell("afterGroupContaining")
                                                                    _stmt_stack[-1].append(value_103)
                                                                    value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_102, value_103)
                                                                    _stmt_stack[-1].append(value_104)
                                                                    value_105 = _Cell(value_104)
                                                                    _stmt_stack[-1].append(value_105)
                                                                    value_106 = local_t2p_l74_dfd2936577_0.get()
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = _Cell(value_106)
                                                                    _stmt_stack[-1].append(value_107)
                                                                    value_108 = local_t2p_l76_7abea40ec6_5.get()
                                                                    _stmt_stack[-1].append(value_108)
                                                                    value_109 = _Cell(value_108)
                                                                    _stmt_stack[-1].append(value_109)
                                                                    value_110 = local_t2p_l81_ac80d6242e_42
                                                                    value_111 = _Cell(value_110)
                                                                    _stmt_stack[-1].append(value_111)
                                                                    def value_112(capture0, capture1, capture2):
                                                                        def invoke(argument3):
                                                                            return fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb(state, capture0, capture1, capture2, _Cell(argument3))
                                                                        def clone():
                                                                            value_113 = capture0.get()
                                                                            value_114 = _Cell(value_113)
                                                                            value_115 = capture1.get()
                                                                            value_116 = _Cell(value_115)
                                                                            value_117 = capture2.get()
                                                                            value_118 = _Cell(value_117)
                                                                            return value_112(value_114, value_116, value_118)
                                                                        return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb), (state, capture0, capture1, capture2,))
                                                                    value_119 = _roots.keep(value_112(value_107, value_109, value_111))
                                                                    value_120 = _Cell(value_119)
                                                                    _stmt_stack[-1].append(value_120)
                                                                    value_121 = fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80(state, value_105, value_120)
                                                                    local_t2p_l82_620cd159b2_43 = value_121
                                                            else:
                                                                pass
                                                value_57()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_122():
                                                    nonlocal local_t2p_l79_e582939d8a_25, local_t2p_l81_ac80d6242e_42, local_t2p_l82_620cd159b2_43, local_t2p_l83_8862fa430a_44
                                                    try:
                                                        value_123 = local_t2p_l83_8862fa430a_44
                                                        value_124 = value_123 + 1.0
                                                        local_t2p_l83_8862fa430a_44 = value_124
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_122()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_125 = local_t2p_l79_e582939d8a_25
                                value_126 = value_125 + 1.0
                                local_t2p_l79_e582939d8a_25 = value_126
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
                value_127 = local_t2p_l76_7abea40ec6_5.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = fn_t2p_rt_electron_menu_order_ts_topologica_9781b6ba0d(state, value_128)
                _stmt_stack[-1].append(value_129)
                local_t2p_l85_d19e62c43f_129 = value_129
                _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_129)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_131 = _Vector([], 0)
                        local_t2p_l86_e42fdd540d_131 = _roots.bind(_Cell(value_131))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_133 = _roots.keep(local_t2p_l86_e42fdd540d_131)
                    value_134 = value_133
                local_t2p_l87_b8501ed3b0_134 = value_134
                _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_134)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l88_53a4f681e3_135 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_137 = local_t2p_l88_53a4f681e3_135
                            value_138 = local_t2p_l85_d19e62c43f_129
                            if value_138 is None:
                                raise PortableFault(1, None)
                            value_139 = value_138.get()
                            value_140 = len(value_139.cells)
                            value_141 = int(value_140) & ((1 << 64) - 1)
                            value_142 = float(value_141)
                            value_143 = value_137 < value_142
                            value_144 = value_143
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_144:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_145 = local_t2p_l87_b8501ed3b0_134
                                if value_145 is None:
                                    raise PortableFault(1, None)
                                value_146 = value_145.get()
                                _stmt_stack[-1].append(value_146)
                                value_147 = local_t2p_l74_dfd2936577_0.get()
                                _stmt_stack[-1].append(value_147)
                                if value_147 is None:
                                    raise PortableFault(1, None)
                                value_148 = value_147.get()
                                _stmt_stack[-1].append(value_148)
                                value_149 = local_t2p_l85_d19e62c43f_129
                                if value_149 is None:
                                    raise PortableFault(1, None)
                                value_150 = value_149.get()
                                _stmt_stack[-1].append(value_150)
                                value_151 = local_t2p_l88_53a4f681e3_135
                                value_152 = value_151
                                if math.isnan(value_152):
                                    value_152 = 0
                                elif math.isinf(value_152):
                                    value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                                else:
                                    value_152 = int(value_152)
                                value_153 = int(value_152) & ((1 << 64) - 1)
                                if value_153 < 0 or value_153 >= len(value_150.cells):
                                    raise PortableFault(1, None)
                                value_154 = value_150.cells[value_153].get()
                                value_155 = value_154
                                if math.isnan(value_155):
                                    value_155 = 0
                                elif math.isinf(value_155):
                                    value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                                else:
                                    value_155 = int(value_155)
                                value_156 = int(value_155) & ((1 << 64) - 1)
                                if value_156 < 0 or value_156 >= len(value_148.cells):
                                    raise PortableFault(1, None)
                                value_157 = value_148.cells[value_156].get()
                                _stmt_stack[-1].append(value_157)
                                value_158 = value_146.capacity
                                try:
                                    value_146.cells.append(_Cell(value_157))
                                    value_159 = len(value_146.cells)
                                    value_146.capacity = value_158 if value_159 <= value_158 else max(value_159, max(1, value_158 * 2))
                                    if value_146.capacity != value_158:
                                        value_146.owner = object()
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
                                value_160 = local_t2p_l88_53a4f681e3_135
                                value_161 = value_160 + 1.0
                                local_t2p_l88_53a4f681e3_135 = value_161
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
                value_162 = local_t2p_l87_b8501ed3b0_134
                _roots.operands[0].append(value_162)
                return value_162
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

_linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e = False
def fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e"
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e = True
    with state._heap.frame(state, (local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l89_8ab40717a2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l90_7eadb0def4_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l91_73f9084c56_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l91_73f9084c56_8)
                    value_11 = value_10
                local_t2p_l92_887e886a3b_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l90_7eadb0def4_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("length")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_17)
                local_t2p_l93_bae8f70828_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l94_457d2acd90_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l94_457d2acd90_19
                            value_22 = local_t2p_l93_bae8f70828_18
                            value_23 = value_21 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_25 = local_t2p_l90_7eadb0def4_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                with _roots.heap.scope_context:
                                    try:
                                        value_27 = local_t2p_l94_457d2acd90_19
                                        local_t2p_l95_83189293b8_27 = value_27
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_29 = local_t2p_l95_83189293b8_27
                                    value_30 = value_29 == 0.0
                                    if value_30:
                                        value_31 = "0"
                                    else:
                                        value_32 = local_t2p_l95_83189293b8_27
                                        value_33 = _roots.keep(_t2p_float_text(value_32, 64, "Decimal"))
                                        value_31 = value_33
                                    value_34 = _roots.keep(value_31)
                                value_35 = "" + value_34
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_26, value_36)
                                if value_37:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_38 = local_t2p_l90_7eadb0def4_1.get()
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = _Cell(value_38)
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = local_t2p_l94_457d2acd90_19
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_39, value_41)
                                            _stmt_stack[-1].append(value_42)
                                            local_t2p_l96_15cb31a92e_42 = _roots.bind(_Cell(value_42))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_44 = local_t2p_l96_15cb31a92e_42.get()
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = _Cell(value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0(state, value_45)
                                            if value_46:
                                                def value_47():
                                                    nonlocal local_t2p_l93_bae8f70828_18, local_t2p_l94_457d2acd90_19
                                                    with _roots.heap.statement_context:
                                                        value_48 = local_t2p_l92_887e886a3b_11.get()
                                                        _stmt_stack[-1].append(value_48)
                                                        if value_48 is None:
                                                            raise PortableFault(1, None)
                                                        value_49 = value_48.get()
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = local_t2p_l96_15cb31a92e_42.get()
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = value_49.capacity
                                                        try:
                                                            value_49.cells.append(_Cell(value_50))
                                                            value_52 = len(value_49.cells)
                                                            value_49.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                                                            if value_49.capacity != value_51:
                                                                value_49.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_47()
                                            else:
                                                pass
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_53 = local_t2p_l94_457d2acd90_19
                                value_54 = value_53 + 1.0
                                local_t2p_l94_457d2acd90_19 = value_54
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
                value_55 = local_t2p_l90_7eadb0def4_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("length")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_59)
                local_t2p_l97_710aa6b62f_60 = value_60
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                                value_62 = _Vector([], 0)
                                local_t2p_l98_fb80d8a83a_62 = _roots.bind(_Cell(value_62))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_64 = _roots.keep(local_t2p_l98_fb80d8a83a_62)
                            value_65 = value_64
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _roots.keep(_Vector([value_66], 1))
                        local_t2p_l99_92f082e013_67 = _roots.bind(_Cell(value_67))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = _roots.keep(local_t2p_l99_92f082e013_67)
                    value_70 = value_69
                local_t2p_l100_b145b592de_70 = _roots.bind(_Cell(value_70))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l101_11840e347f_71 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_73 = local_t2p_l101_11840e347f_71
                            value_74 = local_t2p_l97_710aa6b62f_60
                            value_75 = value_73 < value_74
                            value_76 = value_75
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_76:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_77 = local_t2p_l90_7eadb0def4_1.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                with _roots.heap.scope_context:
                                    try:
                                        value_79 = local_t2p_l101_11840e347f_71
                                        local_t2p_l102_cfdbf1cea5_79 = value_79
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_81 = local_t2p_l102_cfdbf1cea5_79
                                    value_82 = value_81 == 0.0
                                    if value_82:
                                        value_83 = "0"
                                    else:
                                        value_84 = local_t2p_l102_cfdbf1cea5_79
                                        value_85 = _roots.keep(_t2p_float_text(value_84, 64, "Decimal"))
                                        value_83 = value_85
                                    value_86 = _roots.keep(value_83)
                                value_87 = "" + value_86
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_78, value_88)
                                if value_89:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_90 = local_t2p_l90_7eadb0def4_1.get()
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell(value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = local_t2p_l101_11840e347f_71
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_91, value_93)
                                            _stmt_stack[-1].append(value_94)
                                            local_t2p_l103_c6600a5705_94 = _roots.bind(_Cell(value_94))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_96 = local_t2p_l100_b145b592de_70.get()
                                            if value_96 is None:
                                                raise PortableFault(1, None)
                                            value_97 = value_96.get()
                                            value_98 = local_t2p_l100_b145b592de_70.get()
                                            if value_98 is None:
                                                raise PortableFault(1, None)
                                            value_99 = value_98.get()
                                            value_100 = len(value_99.cells)
                                            value_101 = int(value_100) & ((1 << 64) - 1)
                                            value_102 = float(value_101)
                                            value_103 = value_102 - 1.0
                                            value_104 = value_103
                                            if math.isnan(value_104):
                                                value_104 = 0
                                            elif math.isinf(value_104):
                                                value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                            else:
                                                value_104 = int(value_104)
                                            value_105 = int(value_104) & ((1 << 64) - 1)
                                            if value_105 < 0 or value_105 >= len(value_97.cells):
                                                raise PortableFault(1, None)
                                            value_106 = value_97.cells[value_105].get()
                                            local_t2p_l104_7e36effbcb_106 = _roots.bind(_Cell(value_106))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_108 = local_t2p_l103_c6600a5705_94.get()
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell(value_108)
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0(state, value_109)
                                            if value_110:
                                                def value_111():
                                                    nonlocal local_t2p_l101_11840e347f_71, local_t2p_l93_bae8f70828_18, local_t2p_l97_710aa6b62f_60
                                                    with _roots.heap.statement_context:
                                                        value_112 = local_t2p_l104_7e36effbcb_106.get()
                                                        _stmt_stack[-1].append(value_112)
                                                        if value_112 is None:
                                                            raise PortableFault(1, None)
                                                        value_113 = value_112.get()
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = len(value_113.cells)
                                                        value_115 = int(value_114) & ((1 << 64) - 1)
                                                        value_116 = float(value_115)
                                                        value_117 = value_116 > 0.0
                                                        if value_117:
                                                            with _roots.heap.statement_context:
                                                                value_118 = local_t2p_l100_b145b592de_70.get()
                                                                _stmt_stack[-1].append(value_118)
                                                                if value_118 is None:
                                                                    raise PortableFault(1, None)
                                                                value_119 = value_118.get()
                                                                _stmt_stack[-1].append(value_119)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_120 = _Vector([], 0)
                                                                        local_t2p_l105_94afa48e74_120 = _roots.bind(_Cell(value_120))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_122 = _roots.keep(local_t2p_l105_94afa48e74_120)
                                                                    value_123 = value_122
                                                                value_124 = value_119.capacity
                                                                try:
                                                                    value_119.cells.append(_Cell(value_123))
                                                                    value_125 = len(value_119.cells)
                                                                    value_119.capacity = value_124 if value_125 <= value_124 else max(value_125, max(1, value_124 * 2))
                                                                    if value_119.capacity != value_124:
                                                                        value_119.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                value_111()
                                            else:
                                                def value_126():
                                                    nonlocal local_t2p_l101_11840e347f_71, local_t2p_l93_bae8f70828_18, local_t2p_l97_710aa6b62f_60
                                                    with _roots.heap.statement_context:
                                                        value_127 = local_t2p_l104_7e36effbcb_106.get()
                                                        _stmt_stack[-1].append(value_127)
                                                        if value_127 is None:
                                                            raise PortableFault(1, None)
                                                        value_128 = value_127.get()
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = local_t2p_l103_c6600a5705_94.get()
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = value_128.capacity
                                                        try:
                                                            value_128.cells.append(_Cell(value_129))
                                                            value_131 = len(value_128.cells)
                                                            value_128.capacity = value_130 if value_131 <= value_130 else max(value_131, max(1, value_130 * 2))
                                                            if value_128.capacity != value_130:
                                                                value_128.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_126()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_132 = local_t2p_l101_11840e347f_71
                                value_133 = value_132 + 1.0
                                local_t2p_l101_11840e347f_71 = value_133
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
                value_134 = local_t2p_l100_b145b592de_70.get()
                _stmt_stack[-1].append(value_134)
                if value_134 is None:
                    raise PortableFault(1, None)
                value_135 = value_134.get()
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l100_b145b592de_70.get()
                _stmt_stack[-1].append(value_136)
                if value_136 is None:
                    raise PortableFault(1, None)
                value_137 = value_136.get()
                _stmt_stack[-1].append(value_137)
                value_138 = len(value_137.cells)
                value_139 = int(value_138) & ((1 << 64) - 1)
                value_140 = float(value_139)
                value_141 = value_140 - 1.0
                value_142 = value_141
                if math.isnan(value_142):
                    value_142 = 0
                elif math.isinf(value_142):
                    value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                else:
                    value_142 = int(value_142)
                value_143 = int(value_142) & ((1 << 64) - 1)
                if value_143 < 0 or value_143 >= len(value_135.cells):
                    raise PortableFault(1, None)
                value_144 = value_135.cells[value_143].get()
                _stmt_stack[-1].append(value_144)
                if value_144 is None:
                    raise PortableFault(1, None)
                value_145 = value_144.get()
                _stmt_stack[-1].append(value_145)
                value_146 = len(value_145.cells)
                value_147 = int(value_146) & ((1 << 64) - 1)
                value_148 = float(value_147)
                value_149 = value_148 == 0.0
                if value_149:
                    _stmt_stack.append([])
                    try:
                        value_150 = local_t2p_l100_b145b592de_70.get()
                        _stmt_stack[-1].append(value_150)
                        if value_150 is None:
                            raise PortableFault(1, None)
                        value_151 = value_150.get()
                        _stmt_stack[-1].append(value_151)
                        value_152 = len(value_151.cells)
                        value_153 = int(value_152) & ((1 << 64) - 1)
                        value_154 = value_153 > 0
                        if value_154:
                            _stmt_stack.append([])
                            try:
                                value_155 = local_t2p_l100_b145b592de_70.get()
                                _stmt_stack[-1].append(value_155)
                                value_156 = local_t2p_l100_b145b592de_70.get()
                                _stmt_stack[-1].append(value_156)
                                if value_156 is None:
                                    raise PortableFault(1, None)
                                value_157 = value_156.get()
                                _stmt_stack[-1].append(value_157)
                                value_158 = len(value_157.cells)
                                value_159 = int(value_158) & ((1 << 64) - 1)
                                value_160 = value_159 - 1
                                value_161 = int(value_160) & ((1 << 64) - 1)
                                if value_155 is None:
                                    raise PortableFault(1, None)
                                value_162 = value_155.get()
                                _stmt_stack[-1].append(value_162)
                                if value_161 < 0 or value_161 > len(value_162.cells):
                                    raise PortableFault(1, None)
                                for value_163 in value_162.cells[value_161:]:
                                    value_163.clear()
                                del value_162.cells[value_161:]
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                while True:
                    _stmt_stack.append([])
                    try:
                        value_164 = local_t2p_l100_b145b592de_70.get()
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a(state, value_165)
                        value_167 = value_166
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_167:
                        break
                    try:
                        pass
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
                with _roots.heap.scope_context:
                    try:
                        value_168 = _Vector([], 0)
                        local_t2p_l106_ce297db04e_168 = _roots.bind(_Cell(value_168))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_170 = _roots.keep(local_t2p_l106_ce297db04e_168)
                    value_171 = value_170
                local_t2p_l107_4e12ac27c8_171 = value_171
                _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_171)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l108_d9cd7b3475_172 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_174 = local_t2p_l108_d9cd7b3475_172
                            value_175 = local_t2p_l100_b145b592de_70.get()
                            if value_175 is None:
                                raise PortableFault(1, None)
                            value_176 = value_175.get()
                            value_177 = len(value_176.cells)
                            value_178 = int(value_177) & ((1 << 64) - 1)
                            value_179 = float(value_178)
                            value_180 = value_174 < value_179
                            value_181 = value_180
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_181:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_182 = local_t2p_l107_4e12ac27c8_171
                                if value_182 is None:
                                    raise PortableFault(1, None)
                                value_183 = value_182.get()
                                _stmt_stack[-1].append(value_183)
                                value_184 = local_t2p_l100_b145b592de_70.get()
                                _stmt_stack[-1].append(value_184)
                                if value_184 is None:
                                    raise PortableFault(1, None)
                                value_185 = value_184.get()
                                _stmt_stack[-1].append(value_185)
                                value_186 = local_t2p_l108_d9cd7b3475_172
                                value_187 = value_186
                                if math.isnan(value_187):
                                    value_187 = 0
                                elif math.isinf(value_187):
                                    value_187 = ((1 << 64) - 1) if value_187 > 0 else 0
                                else:
                                    value_187 = int(value_187)
                                value_188 = int(value_187) & ((1 << 64) - 1)
                                if value_188 < 0 or value_188 >= len(value_185.cells):
                                    raise PortableFault(1, None)
                                value_189 = value_185.cells[value_188].get()
                                _stmt_stack[-1].append(value_189)
                                value_190 = _Cell(value_189)
                                _stmt_stack[-1].append(value_190)
                                value_191 = fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476(state, value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = value_183.capacity
                                try:
                                    value_183.cells.append(_Cell(value_191))
                                    value_193 = len(value_183.cells)
                                    value_183.capacity = value_192 if value_193 <= value_192 else max(value_193, max(1, value_192 * 2))
                                    if value_183.capacity != value_192:
                                        value_183.owner = object()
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
                                value_194 = local_t2p_l108_d9cd7b3475_172
                                value_195 = value_194 + 1.0
                                local_t2p_l108_d9cd7b3475_172 = value_195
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
                value_196 = local_t2p_l107_4e12ac27c8_171
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3(state, value_197)
                _stmt_stack[-1].append(value_198)
                local_t2p_l109_9cb708f1bd_198 = value_198
                _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_198)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_200 = _Vector([], 0)
                        local_t2p_l110_ea352cdc7a_200 = _roots.bind(_Cell(value_200))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_202 = _roots.keep(local_t2p_l110_ea352cdc7a_200)
                    value_203 = value_202
                local_t2p_l111_90fcc95819_203 = _roots.bind(_Cell(value_203))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l112_d2555c70f0_204 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l113_2af19f2002_205 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_207 = local_t2p_l113_2af19f2002_205
                            value_208 = local_t2p_l109_9cb708f1bd_198
                            if value_208 is None:
                                raise PortableFault(1, None)
                            value_209 = value_208.get()
                            value_210 = len(value_209.cells)
                            value_211 = int(value_210) & ((1 << 64) - 1)
                            value_212 = float(value_211)
                            value_213 = value_207 < value_212
                            value_214 = value_213
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_214:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_215 = local_t2p_l109_9cb708f1bd_198
                                    if value_215 is None:
                                        raise PortableFault(1, None)
                                    value_216 = value_215.get()
                                    value_217 = local_t2p_l113_2af19f2002_205
                                    value_218 = value_217
                                    if math.isnan(value_218):
                                        value_218 = 0
                                    elif math.isinf(value_218):
                                        value_218 = ((1 << 64) - 1) if value_218 > 0 else 0
                                    else:
                                        value_218 = int(value_218)
                                    value_219 = int(value_218) & ((1 << 64) - 1)
                                    if value_219 < 0 or value_219 >= len(value_216.cells):
                                        raise PortableFault(1, None)
                                    value_220 = value_216.cells[value_219].get()
                                    local_t2p_l114_c1b047f1d0_220 = _roots.bind(_Cell(value_220))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_222 = local_t2p_l113_2af19f2002_205
                                    value_223 = value_222 > 0.0
                                    value_224 = value_223
                                    if value_223:
                                        value_225 = local_t2p_l114_c1b047f1d0_220.get()
                                        _stmt_stack[-1].append(value_225)
                                        if value_225 is None:
                                            raise PortableFault(1, None)
                                        value_226 = value_225.get()
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = len(value_226.cells)
                                        value_228 = int(value_227) & ((1 << 64) - 1)
                                        value_229 = float(value_228)
                                        value_230 = value_229 > 0.0
                                        value_224 = value_230
                                    if value_224:
                                        def value_231():
                                            nonlocal local_t2p_l112_d2555c70f0_204, local_t2p_l113_2af19f2002_205, local_t2p_l93_bae8f70828_18, local_t2p_l97_710aa6b62f_60
                                            with _roots.heap.statement_context:
                                                value_232 = local_t2p_l112_d2555c70f0_204
                                                value_233 = local_t2p_l92_887e886a3b_11.get()
                                                _stmt_stack[-1].append(value_233)
                                                if value_233 is None:
                                                    raise PortableFault(1, None)
                                                value_234 = value_233.get()
                                                _stmt_stack[-1].append(value_234)
                                                value_235 = len(value_234.cells)
                                                value_236 = int(value_235) & ((1 << 64) - 1)
                                                value_237 = float(value_236)
                                                value_238 = value_232 < value_237
                                                if value_238:
                                                    with _roots.heap.statement_context:
                                                        value_239 = local_t2p_l111_90fcc95819_203.get()
                                                        _stmt_stack[-1].append(value_239)
                                                        if value_239 is None:
                                                            raise PortableFault(1, None)
                                                        value_240 = value_239.get()
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = local_t2p_l92_887e886a3b_11.get()
                                                        _stmt_stack[-1].append(value_241)
                                                        if value_241 is None:
                                                            raise PortableFault(1, None)
                                                        value_242 = value_241.get()
                                                        _stmt_stack[-1].append(value_242)
                                                        value_243 = local_t2p_l112_d2555c70f0_204
                                                        value_244 = value_243
                                                        if math.isnan(value_244):
                                                            value_244 = 0
                                                        elif math.isinf(value_244):
                                                            value_244 = ((1 << 64) - 1) if value_244 > 0 else 0
                                                        else:
                                                            value_244 = int(value_244)
                                                        value_245 = int(value_244) & ((1 << 64) - 1)
                                                        if value_245 < 0 or value_245 >= len(value_242.cells):
                                                            raise PortableFault(1, None)
                                                        value_246 = value_242.cells[value_245].get()
                                                        _stmt_stack[-1].append(value_246)
                                                        value_247 = value_240.capacity
                                                        try:
                                                            value_240.cells.append(_Cell(value_246))
                                                            value_248 = len(value_240.cells)
                                                            value_240.capacity = value_247 if value_248 <= value_247 else max(value_248, max(1, value_247 * 2))
                                                            if value_240.capacity != value_247:
                                                                value_240.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                    try:
                                                        value_249 = local_t2p_l112_d2555c70f0_204
                                                        value_250 = value_249 + 1.0
                                                        local_t2p_l112_d2555c70f0_204 = value_250
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_251 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                            _stmt_stack[-1].append(value_251)
                                                            local_t2p_l115_7d3eede67d_251 = value_251
                                                            _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_251)
                                                        with _roots.heap.statement_context:
                                                            value_253 = local_t2p_l115_7d3eede67d_251
                                                            value_254 = _Cell(value_253)
                                                            _stmt_stack[-1].append(value_254)
                                                            value_255 = _Cell("type")
                                                            _stmt_stack[-1].append(value_255)
                                                            value_256 = _Cell("separator")
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_256)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = _Cell(value_257)
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_254, value_255, value_258)
                                                        with _roots.heap.statement_context:
                                                            value_260 = local_t2p_l111_90fcc95819_203.get()
                                                            _stmt_stack[-1].append(value_260)
                                                            if value_260 is None:
                                                                raise PortableFault(1, None)
                                                            value_261 = value_260.get()
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = local_t2p_l115_7d3eede67d_251
                                                            value_263 = value_261.capacity
                                                            try:
                                                                value_261.cells.append(_Cell(value_262))
                                                                value_264 = len(value_261.cells)
                                                                value_261.capacity = value_263 if value_264 <= value_263 else max(value_264, max(1, value_263 * 2))
                                                                if value_261.capacity != value_263:
                                                                    value_261.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                        value_231()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l116_1b5eaeac14_264 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_266 = local_t2p_l116_1b5eaeac14_264
                                                value_267 = local_t2p_l114_c1b047f1d0_220.get()
                                                if value_267 is None:
                                                    raise PortableFault(1, None)
                                                value_268 = value_267.get()
                                                value_269 = len(value_268.cells)
                                                value_270 = int(value_269) & ((1 << 64) - 1)
                                                value_271 = float(value_270)
                                                value_272 = value_266 < value_271
                                                value_273 = value_272
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_273:
                                                break
                                            try:
                                                def value_274():
                                                    nonlocal local_t2p_l112_d2555c70f0_204, local_t2p_l113_2af19f2002_205, local_t2p_l116_1b5eaeac14_264, local_t2p_l93_bae8f70828_18, local_t2p_l97_710aa6b62f_60
                                                    with _roots.heap.statement_context:
                                                        value_275 = local_t2p_l111_90fcc95819_203.get()
                                                        _stmt_stack[-1].append(value_275)
                                                        if value_275 is None:
                                                            raise PortableFault(1, None)
                                                        value_276 = value_275.get()
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = local_t2p_l114_c1b047f1d0_220.get()
                                                        _stmt_stack[-1].append(value_277)
                                                        if value_277 is None:
                                                            raise PortableFault(1, None)
                                                        value_278 = value_277.get()
                                                        _stmt_stack[-1].append(value_278)
                                                        value_279 = local_t2p_l116_1b5eaeac14_264
                                                        value_280 = value_279
                                                        if math.isnan(value_280):
                                                            value_280 = 0
                                                        elif math.isinf(value_280):
                                                            value_280 = ((1 << 64) - 1) if value_280 > 0 else 0
                                                        else:
                                                            value_280 = int(value_280)
                                                        value_281 = int(value_280) & ((1 << 64) - 1)
                                                        if value_281 < 0 or value_281 >= len(value_278.cells):
                                                            raise PortableFault(1, None)
                                                        value_282 = value_278.cells[value_281].get()
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = value_276.capacity
                                                        try:
                                                            value_276.cells.append(_Cell(value_282))
                                                            value_284 = len(value_276.cells)
                                                            value_276.capacity = value_283 if value_284 <= value_283 else max(value_284, max(1, value_283 * 2))
                                                            if value_276.capacity != value_283:
                                                                value_276.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_274()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_285():
                                                    nonlocal local_t2p_l112_d2555c70f0_204, local_t2p_l113_2af19f2002_205, local_t2p_l116_1b5eaeac14_264, local_t2p_l93_bae8f70828_18, local_t2p_l97_710aa6b62f_60
                                                    try:
                                                        value_286 = local_t2p_l116_1b5eaeac14_264
                                                        value_287 = value_286 + 1.0
                                                        local_t2p_l116_1b5eaeac14_264 = value_287
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_285()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_288 = local_t2p_l113_2af19f2002_205
                                value_289 = value_288 + 1.0
                                local_t2p_l113_2af19f2002_205 = value_289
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
                    local_t2p_l117_eddef7ff3e_289 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_291 = local_t2p_l117_eddef7ff3e_289
                            value_292 = local_t2p_l111_90fcc95819_203.get()
                            if value_292 is None:
                                raise PortableFault(1, None)
                            value_293 = value_292.get()
                            value_294 = len(value_293.cells)
                            value_295 = int(value_294) & ((1 << 64) - 1)
                            value_296 = float(value_295)
                            value_297 = value_291 < value_296
                            value_298 = value_297
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_298:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_299 = local_t2p_l111_90fcc95819_203.get()
                                    if value_299 is None:
                                        raise PortableFault(1, None)
                                    value_300 = value_299.get()
                                    value_301 = local_t2p_l117_eddef7ff3e_289
                                    value_302 = value_301
                                    if math.isnan(value_302):
                                        value_302 = 0
                                    elif math.isinf(value_302):
                                        value_302 = ((1 << 64) - 1) if value_302 > 0 else 0
                                    else:
                                        value_302 = int(value_302)
                                    value_303 = int(value_302) & ((1 << 64) - 1)
                                    if value_303 < 0 or value_303 >= len(value_300.cells):
                                        raise PortableFault(1, None)
                                    value_304 = value_300.cells[value_303].get()
                                    local_t2p_l118_0f6ac37989_304 = _roots.bind(_Cell(value_304))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_306 = local_t2p_l118_0f6ac37989_304.get()
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = _Cell(value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _Cell("submenu")
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_307, value_308)
                                    _stmt_stack[-1].append(value_309)
                                    local_t2p_l119_ee62bc8e3f_309 = value_309
                                    _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_309)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_311 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb(state)
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = _Cell(value_311)
                                    _stmt_stack[-1].append(value_312)
                                    value_313 = _Cell("isArray")
                                    _stmt_stack[-1].append(value_313)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_314 = local_t2p_l119_ee62bc8e3f_309
                                            value_315 = _Cell(value_314)
                                            value_316 = _Vector([value_315], 1)
                                            local_t2p_l120_83e9545801_316 = _roots.bind(_Cell(value_316))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_318 = _roots.keep(local_t2p_l120_83e9545801_316)
                                        value_319 = value_318
                                    value_320 = _Cell(value_319)
                                    _stmt_stack[-1].append(value_320)
                                    value_321 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7(state, value_312, value_313, value_320)
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = _Cell(value_321)
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_322)
                                    if value_323:
                                        def value_324():
                                            nonlocal local_t2p_l112_d2555c70f0_204, local_t2p_l117_eddef7ff3e_289, local_t2p_l93_bae8f70828_18, local_t2p_l97_710aa6b62f_60
                                            with _roots.heap.statement_context:
                                                value_325 = local_t2p_l118_0f6ac37989_304.get()
                                                _stmt_stack[-1].append(value_325)
                                                value_326 = _Cell(value_325)
                                                _stmt_stack[-1].append(value_326)
                                                value_327 = _Cell("submenu")
                                                _stmt_stack[-1].append(value_327)
                                                value_328 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_327)
                                                _stmt_stack[-1].append(value_328)
                                                value_329 = _Cell(value_328)
                                                _stmt_stack[-1].append(value_329)
                                                value_330 = local_t2p_l89_8ab40717a2_0.get()
                                                _stmt_stack[-1].append(value_330)
                                                value_331 = _Cell(value_330)
                                                _stmt_stack[-1].append(value_331)
                                                value_332 = local_t2p_l118_0f6ac37989_304.get()
                                                _stmt_stack[-1].append(value_332)
                                                value_333 = _Cell(value_332)
                                                _stmt_stack[-1].append(value_333)
                                                value_334 = _Cell("submenu")
                                                _stmt_stack[-1].append(value_334)
                                                value_335 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_333, value_334)
                                                _stmt_stack[-1].append(value_335)
                                                value_336 = _Cell(value_335)
                                                _stmt_stack[-1].append(value_336)
                                                value_337 = fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e(state, value_331, value_336)
                                                _stmt_stack[-1].append(value_337)
                                                value_338 = _Cell(value_337)
                                                _stmt_stack[-1].append(value_338)
                                                value_339 = _Cell(True)
                                                _stmt_stack[-1].append(value_339)
                                                value_340 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_326, value_329, value_338, value_339)
                                        value_324()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_341 = local_t2p_l117_eddef7ff3e_289
                                value_342 = value_341 + 1.0
                                local_t2p_l117_eddef7ff3e_289 = value_342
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
                value_343 = local_t2p_l89_8ab40717a2_0.get()
                _stmt_stack[-1].append(value_343)
                value_344 = _Cell(value_343)
                _stmt_stack[-1].append(value_344)
                value_345 = local_t2p_l90_7eadb0def4_1.get()
                _stmt_stack[-1].append(value_345)
                value_346 = _Cell(value_345)
                _stmt_stack[-1].append(value_346)
                value_347 = fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_344, value_346)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_348 = local_t2p_l111_90fcc95819_203.get()
                _stmt_stack[-1].append(value_348)
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_349)
                _stmt_stack[-1].append(value_350)
                _roots.operands[0].append(value_350)
                return value_350
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1 = False
def fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1"
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1 = True
    with state._heap.frame(state, (local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l121_e79894b9e9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l122_6062ad4e09_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l122_6062ad4e09_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l123_b768544202_10 = value_10
                _roots.scopes[-1].append(local_t2p_l123_b768544202_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_12 = _Vector([], 0)
                        local_t2p_l124_90f030d837_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l124_90f030d837_12)
                    value_15 = value_14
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
                with _roots.heap.scope_context:
                    try:
                        value_17 = _Vector([], 0)
                        local_t2p_l126_a538c967b7_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l126_a538c967b7_17)
                    value_20 = value_19
                local_t2p_l127_ca7e0756c7_20 = value_20
                _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l128_3a025aedb1_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l128_3a025aedb1_21
                            value_24 = local_t2p_l123_b768544202_10
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = len(value_25.cells)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            value_28 = float(value_27)
                            value_29 = value_23 < value_28
                            value_30 = value_29
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_30:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l123_b768544202_10
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l128_3a025aedb1_21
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
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell("visible")
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = False
                                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_40, value_43)
                                value_45 = value_44
                                if not value_44:
                                    value_46 = local_t2p_l123_b768544202_10
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l128_3a025aedb1_21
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
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell("type")
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell("separator")
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_55, value_58)
                                    value_60 = not (value_59)
                                    value_45 = value_60
                                value_61 = value_45
                                if not value_45:
                                    value_62 = local_t2p_l128_3a025aedb1_21
                                    value_63 = value_62 == 0.0
                                    value_61 = value_63
                                value_64 = value_61
                                if not value_61:
                                    value_65 = local_t2p_l123_b768544202_10
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l128_3a025aedb1_21
                                    value_68 = value_67 - 1.0
                                    value_69 = value_68
                                    if math.isnan(value_69):
                                        value_69 = 0
                                    elif math.isinf(value_69):
                                        value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                    else:
                                        value_69 = int(value_69)
                                    value_70 = int(value_69) & ((1 << 64) - 1)
                                    if value_70 < 0 or value_70 >= len(value_66.cells):
                                        raise PortableFault(1, None)
                                    value_71 = value_66.cells[value_70].get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell("type")
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell("separator")
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_75, value_78)
                                    value_80 = not (value_79)
                                    value_64 = value_80
                                if value_64:
                                    with _roots.heap.statement_context:
                                        value_81 = local_t2p_l125_dfc203f750_15
                                        if value_81 is None:
                                            raise PortableFault(1, None)
                                        value_82 = value_81.get()
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = local_t2p_l123_b768544202_10
                                        if value_83 is None:
                                            raise PortableFault(1, None)
                                        value_84 = value_83.get()
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = local_t2p_l128_3a025aedb1_21
                                        value_86 = value_85
                                        if math.isnan(value_86):
                                            value_86 = 0
                                        elif math.isinf(value_86):
                                            value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                                        else:
                                            value_86 = int(value_86)
                                        value_87 = int(value_86) & ((1 << 64) - 1)
                                        if value_87 < 0 or value_87 >= len(value_84.cells):
                                            raise PortableFault(1, None)
                                        value_88 = value_84.cells[value_87].get()
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = value_82.capacity
                                        try:
                                            value_82.cells.append(_Cell(value_88))
                                            value_90 = len(value_82.cells)
                                            value_82.capacity = value_89 if value_90 <= value_89 else max(value_90, max(1, value_89 * 2))
                                            if value_82.capacity != value_89:
                                                value_82.owner = object()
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
                                value_91 = local_t2p_l128_3a025aedb1_21
                                value_92 = value_91 + 1.0
                                local_t2p_l128_3a025aedb1_21 = value_92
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
                    local_t2p_l129_56603719a4_92 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_94 = local_t2p_l129_56603719a4_92
                            value_95 = local_t2p_l125_dfc203f750_15
                            if value_95 is None:
                                raise PortableFault(1, None)
                            value_96 = value_95.get()
                            value_97 = len(value_96.cells)
                            value_98 = int(value_97) & ((1 << 64) - 1)
                            value_99 = float(value_98)
                            value_100 = value_94 < value_99
                            value_101 = value_100
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_101:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_102 = local_t2p_l125_dfc203f750_15
                                if value_102 is None:
                                    raise PortableFault(1, None)
                                value_103 = value_102.get()
                                _stmt_stack[-1].append(value_103)
                                value_104 = local_t2p_l129_56603719a4_92
                                value_105 = value_104
                                if math.isnan(value_105):
                                    value_105 = 0
                                elif math.isinf(value_105):
                                    value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                                else:
                                    value_105 = int(value_105)
                                value_106 = int(value_105) & ((1 << 64) - 1)
                                if value_106 < 0 or value_106 >= len(value_103.cells):
                                    raise PortableFault(1, None)
                                value_107 = value_103.cells[value_106].get()
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell("visible")
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = False
                                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_112,))
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_111, value_114)
                                value_116 = value_115
                                if not value_115:
                                    value_117 = local_t2p_l125_dfc203f750_15
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.get()
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l129_56603719a4_92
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
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell("type")
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_123, value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell("separator")
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_126, value_129)
                                    value_131 = not (value_130)
                                    value_116 = value_131
                                value_132 = value_116
                                if not value_116:
                                    value_133 = local_t2p_l129_56603719a4_92
                                    value_134 = value_133 != 0.0
                                    value_135 = value_134
                                    if value_134:
                                        value_136 = local_t2p_l129_56603719a4_92
                                        value_137 = local_t2p_l125_dfc203f750_15
                                        if value_137 is None:
                                            raise PortableFault(1, None)
                                        value_138 = value_137.get()
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = len(value_138.cells)
                                        value_140 = int(value_139) & ((1 << 64) - 1)
                                        value_141 = float(value_140)
                                        value_142 = value_141 - 1.0
                                        value_143 = value_136 != value_142
                                        value_135 = value_143
                                    value_132 = value_135
                                if value_132:
                                    with _roots.heap.statement_context:
                                        value_144 = local_t2p_l127_ca7e0756c7_20
                                        if value_144 is None:
                                            raise PortableFault(1, None)
                                        value_145 = value_144.get()
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = local_t2p_l125_dfc203f750_15
                                        if value_146 is None:
                                            raise PortableFault(1, None)
                                        value_147 = value_146.get()
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = local_t2p_l129_56603719a4_92
                                        value_149 = value_148
                                        if math.isnan(value_149):
                                            value_149 = 0
                                        elif math.isinf(value_149):
                                            value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                                        else:
                                            value_149 = int(value_149)
                                        value_150 = int(value_149) & ((1 << 64) - 1)
                                        if value_150 < 0 or value_150 >= len(value_147.cells):
                                            raise PortableFault(1, None)
                                        value_151 = value_147.cells[value_150].get()
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = value_145.capacity
                                        try:
                                            value_145.cells.append(_Cell(value_151))
                                            value_153 = len(value_145.cells)
                                            value_145.capacity = value_152 if value_153 <= value_152 else max(value_153, max(1, value_152 * 2))
                                            if value_145.capacity != value_152:
                                                value_145.owner = object()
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
                                value_154 = local_t2p_l129_56603719a4_92
                                value_155 = value_154 + 1.0
                                local_t2p_l129_56603719a4_92 = value_155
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
                value_156 = local_t2p_l121_e79894b9e9_0.get()
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = local_t2p_l122_6062ad4e09_1.get()
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_157, value_159)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_161 = local_t2p_l127_ca7e0756c7_20
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_162)
                _stmt_stack[-1].append(value_163)
                _roots.operands[0].append(value_163)
                return value_163
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe"
    with state._heap.frame(state, (local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l130_57da4bd172_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l131_8161343142_1.get()
                _stmt_stack[-1].append(value_4)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_5 = value_3.invoke(value_4)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2"
    with state._heap.frame(state, (local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = -(1.0)
                local_t2p_l136_ae846fa7aa_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l137_81d478ef98_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l137_81d478ef98_6
                            value_9 = local_t2p_l132_5f21fb8a24_0.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_8 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l132_5f21fb8a24_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l137_81d478ef98_6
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
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l135_096085a258_3.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb(state, value_22, value_24)
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l137_81d478ef98_6
                                        local_t2p_l136_ae846fa7aa_5 = value_26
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
                                value_27 = local_t2p_l137_81d478ef98_6
                                value_28 = value_27 + 1.0
                                local_t2p_l137_81d478ef98_6 = value_28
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
                value_29 = local_t2p_l136_ae846fa7aa_5
                value_30 = value_29 >= 0.0
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l133_93c8fd8dd5_1.get()
                        _stmt_stack[-1].append(value_31)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l136_ae846fa7aa_5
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
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l134_a802cd0be7_2.get()
                        value_39 = value_37.capacity
                        try:
                            value_37.cells.append(_Cell(value_38))
                            value_40 = len(value_37.cells)
                            value_37.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                            if value_37.capacity != value_39:
                                value_37.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470"
    with state._heap.frame(state, (local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = -(1.0)
                local_t2p_l142_7614050236_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l143_6d81c35155_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l143_6d81c35155_6
                            value_9 = local_t2p_l138_ca7e7b6362_0.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_8 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l138_ca7e7b6362_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l143_6d81c35155_6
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
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l141_870182163f_3.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb(state, value_22, value_24)
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l143_6d81c35155_6
                                        local_t2p_l142_7614050236_5 = value_26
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
                                value_27 = local_t2p_l143_6d81c35155_6
                                value_28 = value_27 + 1.0
                                local_t2p_l143_6d81c35155_6 = value_28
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
                value_29 = local_t2p_l142_7614050236_5
                value_30 = value_29 >= 0.0
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l139_5521bc3a57_1.get()
                        _stmt_stack[-1].append(value_31)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l140_e536a2cffc_2.get()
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
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l142_7614050236_5
                        value_39 = value_37.capacity
                        try:
                            value_37.cells.append(_Cell(value_38))
                            value_40 = len(value_37.cells)
                            value_37.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                            if value_37.capacity != value_39:
                                value_37.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f(state, local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f"
    with state._heap.frame(state, (local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l144_afba9a0f90_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l145_0cd52f4c23_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_4.capacity
                try:
                    value_4.cells.append(_Cell(value_5))
                    value_7 = len(value_4.cells)
                    value_4.capacity = value_6 if value_7 <= value_6 else max(value_7, max(1, value_6 * 2))
                    if value_4.capacity != value_6:
                        value_4.owner = object()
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

def fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9(state, local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9"
    with state._heap.frame(state, (local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l146_e0c98ecf34_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l147_f90dc91665_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_4.capacity
                try:
                    value_4.cells.append(_Cell(value_5))
                    value_7 = len(value_4.cells)
                    value_4.capacity = value_6 if value_7 <= value_6 else max(value_7, max(1, value_6 * 2))
                    if value_4.capacity != value_6:
                        value_4.owner = object()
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

def fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, local_t2p_l151_9fc4f6207a_3) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868"
    with state._heap.frame(state, (local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, local_t2p_l151_9fc4f6207a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l148_6d4368a803_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l151_9fc4f6207a_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l150_e87f8ce08f_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da(state, value_6, value_8, value_10)
                local_t2p_l152_3241db987f_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l152_3241db987f_11
                value_14 = value_13 >= 0.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l149_a3697c3e83_1.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l152_3241db987f_11
                        value_18 = value_17
                        if math.isnan(value_18):
                            value_18 = 0
                        elif math.isinf(value_18):
                            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                        else:
                            value_18 = int(value_18)
                        value_19 = int(value_18) & ((1 << 64) - 1)
                        if value_19 < 0 or value_19 >= len(value_16.cells):
                            raise PortableFault(1, None)
                        value_20 = value_16.cells[value_19].get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l150_e87f8ce08f_2.get()
                        value_23 = value_21.capacity
                        try:
                            value_21.cells.append(_Cell(value_22))
                            value_24 = len(value_21.cells)
                            value_21.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                            if value_21.capacity != value_23:
                                value_21.owner = object()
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
                        return True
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

def fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb(state, local_t2p_l153_32630c5be0_0, local_t2p_l154_d6377fcd0c_1, local_t2p_l155_a896252f35_2, local_t2p_l156_cfe87aebb9_3) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb"
    with state._heap.frame(state, (local_t2p_l153_32630c5be0_0, local_t2p_l154_d6377fcd0c_1, local_t2p_l155_a896252f35_2, local_t2p_l156_cfe87aebb9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l153_32630c5be0_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l156_cfe87aebb9_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l155_a896252f35_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da(state, value_6, value_8, value_10)
                local_t2p_l157_50fb04dc1b_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l157_50fb04dc1b_11
                value_14 = value_13 >= 0.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l154_d6377fcd0c_1.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l155_a896252f35_2.get()
                        value_18 = value_17
                        if math.isnan(value_18):
                            value_18 = 0
                        elif math.isinf(value_18):
                            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                        else:
                            value_18 = int(value_18)
                        value_19 = int(value_18) & ((1 << 64) - 1)
                        if value_19 < 0 or value_19 >= len(value_16.cells):
                            raise PortableFault(1, None)
                        value_20 = value_16.cells[value_19].get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l157_50fb04dc1b_11
                        value_23 = value_21.capacity
                        try:
                            value_21.cells.append(_Cell(value_22))
                            value_24 = len(value_21.cells)
                            value_21.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                            if value_21.capacity != value_23:
                                value_21.owner = object()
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
                        return True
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

def fn_t2p_rt_electron_menu_order_ts_methods_43_1d05240bdf(state):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_methods_43_1d05240bdf"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("every", "filter", "reduce", "map", "findIndex", "some", "entries", "find", "push", "splice", "concat", "slice",)]
                        value_2 = _Vector(value_1, 12)
                        local_t2p_l0_f2d30b3280_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l0_f2d30b3280_2)
                    value_5 = value_4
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
