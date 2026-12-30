# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_menu_order_ts_JsMenuIntr_f9391b167e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636643635366537353566366637323634363537323566373437335f7334613733346436353665373534393665373437323639366537333639363337333566333333323337"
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
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l23876_7c18cbeb57_4 = value_4
                _roots.scopes[-1].append(local_t2p_l23876_7c18cbeb57_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l23877_3443d57f9f_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l23877_3443d57f9f_6)
                    value_9 = value_8
                local_t2p_l23878_bdafe4d1d3_9 = value_9
                _roots.scopes[-1].append(local_t2p_l23878_bdafe4d1d3_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l23879_a81ed987c3_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l23879_a81ed987c3_10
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
                                value_20 = local_t2p_l23878_bdafe4d1d3_9
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l23876_7c18cbeb57_4
                                value_23 = _storage._copy_722c8d56560652(value_22, False)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d.get()
                                _stmt_stack[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l23879_a81ed987c3_10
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
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = value_21.capacity
                                try:
                                    value_21.cells.append(_Cell(value_32))
                                    value_34 = len(value_21.cells)
                                    value_21.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                                    if value_21.capacity != value_33:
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
                                value_35 = local_t2p_l23879_a81ed987c3_10
                                value_36 = value_35 + 1.0
                                local_t2p_l23879_a81ed987c3_10 = value_36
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
                        value_37 = local_t2p_l23876_7c18cbeb57_4
                        value_38 = _storage._copy_722c8d56560652(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l23878_bdafe4d1d3_9
                        value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("hasOwn")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("isArray")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _roots.keep(Type_t2p_rt_electron_menu_order_ts_JsMenuIntr_f9391b167e(value_38, value_39, value_40, value_44, value_48))
                        local_t2p_l23880_fc8794096e_49 = _roots.bind(_Cell(value_49))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l23880_fc8794096e_49)
                    value_52 = value_51
                _roots.operands[0].append(value_52)
                return value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, local_t2p_l23881_e7f0571a42_0, local_t2p_l23882_810f940253_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03"
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03 = True
    with state._heap.frame(state, (local_t2p_l23881_e7f0571a42_0, local_t2p_l23882_810f940253_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("isArray")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l23881_e7f0571a42_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: Electron menu ordering requires its original Array.isArray")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_15)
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
                    local_t2p_l23883_88632bf4d2_16 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l23883_88632bf4d2_16
                            value_19 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d.get()
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = len(value_20.cells)
                            value_22 = int(value_21) & ((1 << 64) - 1)
                            value_23 = float(value_22)
                            value_24 = value_18 < value_23
                            value_25 = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_25:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l23881_e7f0571a42_0.get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                                _stmt_stack[-1].append(value_28)
                                value_29 = _storage._copy_722c8d56560652(value_28, False)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d.get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l23883_88632bf4d2_16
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
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l23881_e7f0571a42_0.get()
                                _stmt_stack[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l23883_88632bf4d2_16
                                value_45 = value_44
                                if math.isnan(value_45):
                                    value_45 = 0
                                elif math.isinf(value_45):
                                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                else:
                                    value_45 = int(value_45)
                                value_46 = int(value_45) & ((1 << 64) - 1)
                                if value_46 < 0 or value_46 >= len(value_43.cells):
                                    raise PortableFault(1, None)
                                value_47 = value_43.cells[value_46].get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = _storage._copy_722c8d56560652(value_47, False)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_39, value_49)
                                value_51 = not (value_50)
                                if value_51:
                                    with _roots.heap.statement_context:
                                        value_52 = _Cell("t2p: Electron menu ordering requires its original array intrinsics")
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_52)
                                        _stmt_stack[-1].append(value_53)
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
                                value_54 = local_t2p_l23882_810f940253_1.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = _storage._read_tag_722c8d56560652(value_54, _roots.operands[-1])
                                value_56 = value_55 == 7
                                value_57 = value_56
                                if value_56:
                                    value_58 = local_t2p_l23882_810f940253_1.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _storage._copy_722c8d56560652(value_58, False)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d.get()
                                    _stmt_stack[-1].append(value_61)
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = local_t2p_l23883_88632bf4d2_16
                                    value_64 = value_63
                                    if math.isnan(value_64):
                                        value_64 = 0
                                    elif math.isinf(value_64):
                                        value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                    else:
                                        value_64 = int(value_64)
                                    value_65 = int(value_64) & ((1 << 64) - 1)
                                    if value_65 < 0 or value_65 >= len(value_62.cells):
                                        raise PortableFault(1, None)
                                    value_66 = value_62.cells[value_65].get()
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_60, value_67)
                                    value_57 = value_68
                                if value_57:
                                    with _roots.heap.statement_context:
                                        value_69 = _Cell("t2p: Electron menu ordering with own array method overrides needs admission")
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_69)
                                        _stmt_stack[-1].append(value_70)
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
                                value_71 = local_t2p_l23883_88632bf4d2_16
                                value_72 = value_71 + 1.0
                                local_t2p_l23883_88632bf4d2_16 = value_72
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
                value_73 = local_t2p_l23881_e7f0571a42_0.get()
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
                _stmt_stack[-1].append(value_75)
                value_76 = _storage._copy_722c8d56560652(value_75, False)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("hasOwn")
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l23881_e7f0571a42_0.get()
                _stmt_stack[-1].append(value_81)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _stmt_stack[-1].append(value_82)
                value_83 = (value_82._fields[3].get() if value_82._addressed & (1 << 3) else value_82._fields[3])
                _stmt_stack[-1].append(value_83)
                value_84 = _storage._copy_722c8d56560652(value_83, False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_80, value_85)
                value_87 = not (value_86)
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = _Cell("t2p: Electron menu ordering requires its original Object.hasOwn")
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_88)
                        _stmt_stack[-1].append(value_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
def fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80(state, local_t2p_l23884_028debb764_0, local_t2p_l23885_29a6993290_1) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80"
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80 = True
    with state._heap.frame(state, (local_t2p_l23884_028debb764_0, local_t2p_l23885_29a6993290_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23884_028debb764_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l23886_945a0f0e68_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l23886_945a0f0e68_6.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _storage._copy_722c8d56560652(value_10, False)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(0.0)
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_12, value_13)
                            local_t2p_l23887_ec66d21f2b_14 = value_14
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_16 = local_t2p_l23887_ec66d21f2b_14
                                    value_17 = value_16 >= 0.0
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
                                        value_19 = local_t2p_l23885_29a6993290_1.get()
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l23886_945a0f0e68_6.get()
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _Cell(value_21)
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = local_t2p_l23887_ec66d21f2b_14
                                        value_24 = _Cell(value_23)
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_22, value_24)
                                        _stmt_stack[-1].append(value_25)
                                        if value_19 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_19.invoke(value_25)
                                        if value_26:
                                            def value_27():
                                                nonlocal local_t2p_l23887_ec66d21f2b_14
                                                with _roots.heap.statement_context:
                                                    value_28 = local_t2p_l23886_945a0f0e68_6.get()
                                                    _stmt_stack[-1].append(value_28)
                                                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                                                    _stmt_stack[-1].append(value_29)
                                                    value_30 = _Cell(value_29)
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_30)
                                                with _roots.heap.statement_context:
                                                    raise _Return(True)
                                            value_27()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_32 = local_t2p_l23886_945a0f0e68_6.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l23887_ec66d21f2b_14
                                        value_36 = value_35 + 1.0
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_34, value_37)
                                        local_t2p_l23887_ec66d21f2b_14 = value_38
                                    except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_9:
                        if value_9.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l23888_dd71834db0_38 = _roots.bind(_Cell(value_9.value))
                                _stmt_stack.append([])
                                try:
                                    value_40 = None
                                    try:
                                        try:
                                            def value_42():
                                                _stmt_stack.append([])
                                                try:
                                                    value_43 = local_t2p_l23886_945a0f0e68_6.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_45)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_42()
                                        except _Thrown as value_41:
                                            if value_41.type_key == "_exception_722c8d56560652":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l23889_ecbabe41a8_46 = _roots.bind(_Cell(value_41.value))
                                            else:
                                                raise
                                    except BaseException as value_41:
                                        value_40 = value_41
                                    if not isinstance(value_40, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_40):
                                                pass
                                        except BaseException as value_41:
                                            value_40 = value_41
                                    if value_40 is not None:
                                        raise value_40
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l23888_dd71834db0_38.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _storage._copy_722c8d56560652(value_48, False)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_50)
                                    _stmt_stack[-1].append(value_51)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                except BaseException as value_9:
                    value_8 = value_9
                if not isinstance(value_8, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_8):
                            pass
                    except BaseException as value_9:
                        value_8 = value_9
                if value_8 is not None:
                    raise value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, local_t2p_l23890_82e2cde418_0, local_t2p_l23891_58f4910295_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a"
    with state._heap.frame(state, (local_t2p_l23890_82e2cde418_0, local_t2p_l23891_58f4910295_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23890_82e2cde418_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l23891_58f4910295_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe(state, capture0, _Cell(argument1))
                    def clone():
                        value_9 = capture0.get()
                        value_10 = value_9.clone() if value_9 is not None else None
                        value_11 = _Cell(value_10)
                        return value_8(value_11)
                    return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe), (state, capture0,))
                value_12 = _roots.keep(value_8(value_7))
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80(state, value_5, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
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
def fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c(state, local_t2p_l23892_fc1c5241e1_0):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c"
    global _linked_fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c = True
    with state._heap.frame(state, (local_t2p_l23892_fc1c5241e1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l23893_6d3c37ff7d_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l23893_6d3c37ff7d_2)
                    value_5 = value_4
                local_t2p_l23894_e6493e07c0_5 = value_5
                _roots.scopes[-1].append(local_t2p_l23894_e6493e07c0_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l23892_fc1c5241e1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("length")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_12)
                local_t2p_l23895_5648b7954b_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l23896_17a482b2cc_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l23896_17a482b2cc_14
                            value_17 = local_t2p_l23895_5648b7954b_13
                            value_18 = value_16 < value_17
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
                                value_20 = local_t2p_l23892_fc1c5241e1_0.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _storage._copy_722c8d56560652(value_20, False)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                with _roots.heap.scope_context:
                                    try:
                                        value_23 = local_t2p_l23896_17a482b2cc_14
                                        local_t2p_l23897_b9d1287c16_23 = value_23
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_25 = local_t2p_l23897_b9d1287c16_23
                                    value_26 = value_25 == 0.0
                                    if value_26:
                                        value_27 = "0"
                                    else:
                                        value_28 = local_t2p_l23897_b9d1287c16_23
                                        value_29 = _roots.keep(_t2p_float_text(value_28, 64, "Decimal"))
                                        value_27 = value_29
                                    value_30 = _roots.keep(value_27)
                                value_31 = "" + value_30
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_22, value_32)
                                if value_33:
                                    with _roots.heap.statement_context:
                                        value_34 = local_t2p_l23894_e6493e07c0_5
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l23892_fc1c5241e1_0.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = local_t2p_l23896_17a482b2cc_14
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_38, value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = value_35.capacity
                                        try:
                                            value_35.cells.append(_Cell(value_41))
                                            value_43 = len(value_35.cells)
                                            value_35.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                                            if value_35.capacity != value_42:
                                                value_35.owner = object()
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
                                value_44 = local_t2p_l23896_17a482b2cc_14
                                value_45 = value_44 + 1.0
                                local_t2p_l23896_17a482b2cc_14 = value_45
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
                value_46 = local_t2p_l23894_e6493e07c0_5
                _roots.operands[0].append(value_46)
                return value_46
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
def fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0(state, local_t2p_l23898_41a15153de_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0"
    global _linked_fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0 = True
    with state._heap.frame(state, (local_t2p_l23898_41a15153de_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l23898_41a15153de_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("type")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("separator")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_10)
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l23898_41a15153de_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _storage._copy_722c8d56560652(value_13, False)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell("before")
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18)
                    value_20 = not (value_19)
                    value_12 = value_20
                value_21 = value_12
                if value_12:
                    value_22 = local_t2p_l23898_41a15153de_0.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _storage._copy_722c8d56560652(value_22, False)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell("after")
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27)
                    value_29 = not (value_28)
                    value_21 = value_29
                value_30 = value_21
                if value_21:
                    value_31 = local_t2p_l23898_41a15153de_0.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell("beforeGroupContaining")
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36)
                    value_38 = not (value_37)
                    value_30 = value_38
                value_39 = value_30
                if value_30:
                    value_40 = local_t2p_l23898_41a15153de_0.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = _storage._copy_722c8d56560652(value_40, False)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell("afterGroupContaining")
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45)
                    value_47 = not (value_46)
                    value_39 = value_47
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

_linked_fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da = False
def fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da(state, local_t2p_l23899_d3eb94bc11_0, local_t2p_l23900_3ac5083bba_1, local_t2p_l23901_6141d8516b_2) -> float:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da"
    global _linked_fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da = True
    with state._heap.frame(state, (local_t2p_l23899_d3eb94bc11_0, local_t2p_l23900_3ac5083bba_1, local_t2p_l23901_6141d8516b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l23902_ed86766e25_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l23902_ed86766e25_3
                            value_6 = local_t2p_l23899_d3eb94bc11_0.get()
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
                                value_13 = local_t2p_l23902_ed86766e25_3
                                value_14 = local_t2p_l23901_6141d8516b_2.get()
                                value_15 = value_13 != value_14
                                if value_15:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_16 = local_t2p_l23899_d3eb94bc11_0.get()
                                            if value_16 is None:
                                                raise PortableFault(1, None)
                                            value_17 = value_16.get()
                                            value_18 = local_t2p_l23902_ed86766e25_3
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
                                            local_t2p_l23903_a4d98d58cf_21 = _roots.bind(_Cell(value_21))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            def value_23():
                                                nonlocal local_t2p_l23902_ed86766e25_3
                                                try:
                                                    local_t2p_l23904_cc87fd18cd_23 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_25 = local_t2p_l23904_cc87fd18cd_23
                                                            value_26 = local_t2p_l23903_a4d98d58cf_21.get()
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
                                                                value_33 = local_t2p_l23903_a4d98d58cf_21.get()
                                                                _stmt_stack[-1].append(value_33)
                                                                if value_33 is None:
                                                                    raise PortableFault(1, None)
                                                                value_34 = value_33.get()
                                                                _stmt_stack[-1].append(value_34)
                                                                value_35 = local_t2p_l23904_cc87fd18cd_23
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
                                                                value_39 = _storage._copy_722c8d56560652(value_38, False)
                                                                _stmt_stack[-1].append(value_39)
                                                                value_40 = _Cell(value_39)
                                                                _stmt_stack[-1].append(value_40)
                                                                value_41 = _Cell("id")
                                                                _stmt_stack[-1].append(value_41)
                                                                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, value_41)
                                                                _stmt_stack[-1].append(value_42)
                                                                value_43 = _Cell(value_42)
                                                                _stmt_stack[-1].append(value_43)
                                                                value_44 = local_t2p_l23900_3ac5083bba_1.get()
                                                                _stmt_stack[-1].append(value_44)
                                                                value_45 = _storage._copy_722c8d56560652(value_44, False)
                                                                _stmt_stack[-1].append(value_45)
                                                                value_46 = _Cell(value_45)
                                                                _stmt_stack[-1].append(value_46)
                                                                value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_43, value_46)
                                                                if value_47:
                                                                    with _roots.heap.statement_context:
                                                                        value_48 = local_t2p_l23902_ed86766e25_3
                                                                        return (value_48,)
                                                                else:
                                                                    pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_49 = local_t2p_l23904_cc87fd18cd_23
                                                                value_50 = value_49 + 1.0
                                                                local_t2p_l23904_cc87fd18cd_23 = value_50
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
                                value_51 = local_t2p_l23902_ed86766e25_3
                                value_52 = value_51 + 1.0
                                local_t2p_l23902_ed86766e25_3 = value_52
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
                value_53 = -(1.0)
                return value_53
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
def fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb(state, local_t2p_l23905_46d580dab8_0, local_t2p_l23906_1eef25bd32_1) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb"
    global _linked_fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb = True
    with state._heap.frame(state, (local_t2p_l23905_46d580dab8_0, local_t2p_l23906_1eef25bd32_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23905_46d580dab8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l23906_1eef25bd32_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_8)
                if value_9:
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
                value_10 = local_t2p_l23905_46d580dab8_0.get()
                value_11 = _storage._read_tag_722c8d56560652(value_10, None)
                value_12 = value_11 == 3
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l23906_1eef25bd32_1.get()
                    value_15 = _storage._read_tag_722c8d56560652(value_14, None)
                    value_16 = value_15 == 3
                    value_13 = value_16
                value_17 = value_13
                if value_13:
                    value_18 = local_t2p_l23905_46d580dab8_0.get()
                    if value_18.tag != 3:
                        raise PortableFault(1, None)
                    value_19 = value_18._read(0)
                    value_20 = local_t2p_l23905_46d580dab8_0.get()
                    if value_20.tag != 3:
                        raise PortableFault(1, None)
                    value_21 = value_20._read(0)
                    value_22 = value_19 != value_21
                    value_17 = value_22
                value_23 = value_17
                if value_17:
                    value_24 = local_t2p_l23906_1eef25bd32_1.get()
                    if value_24.tag != 3:
                        raise PortableFault(1, None)
                    value_25 = value_24._read(0)
                    value_26 = local_t2p_l23906_1eef25bd32_1.get()
                    if value_26.tag != 3:
                        raise PortableFault(1, None)
                    value_27 = value_26._read(0)
                    value_28 = value_25 != value_27
                    value_23 = value_28
                return value_23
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

def fn_t2p_rt_electron_menu_order_ts_visit_3048_dfaad2ac97(state, local_t2p_l23907_1704ac3093_0, local_t2p_l23908_b73d4993cb_1, local_t2p_l23909_2334bb1361_2, local_t2p_l23910_97911fc906_3) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_visit_3048_dfaad2ac97"
    with state._heap.frame(state, (local_t2p_l23907_1704ac3093_0, local_t2p_l23908_b73d4993cb_1, local_t2p_l23909_2334bb1361_2, local_t2p_l23910_97911fc906_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l23909_2334bb1361_2.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l23907_1704ac3093_0.get()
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
                    value_13 = local_t2p_l23909_2334bb1361_2.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = local_t2p_l23907_1704ac3093_0.get()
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
                value_19 = local_t2p_l23908_b73d4993cb_1.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = local_t2p_l23907_1704ac3093_0.get()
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
                local_t2p_l23911_9de5cd7535_24 = value_24
                _roots.scopes[-1].append(local_t2p_l23911_9de5cd7535_24)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l23912_016c0392fc_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_27 = local_t2p_l23912_016c0392fc_25
                            value_28 = local_t2p_l23911_9de5cd7535_24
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
                                value_35 = local_t2p_l23911_9de5cd7535_24
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l23912_016c0392fc_25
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
                                value_42 = local_t2p_l23908_b73d4993cb_1.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l23909_2334bb1361_2.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l23910_97911fc906_3.get()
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
                                value_49 = local_t2p_l23912_016c0392fc_25
                                value_50 = value_49 + 1.0
                                local_t2p_l23912_016c0392fc_25 = value_50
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
                value_51 = local_t2p_l23910_97911fc906_3.get()
                _stmt_stack[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l23907_1704ac3093_0.get()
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

def fn_t2p_rt_electron_menu_order_ts_topologica_9781b6ba0d(state, local_t2p_l23913_201036e8b7_0):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_topologica_9781b6ba0d"
    with state._heap.frame(state, (local_t2p_l23913_201036e8b7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l23914_1b69124afc_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l23914_1b69124afc_2)
                    value_5 = value_4
                local_t2p_l23915_f3a7e7ae9b_5 = value_5
                _roots.scopes[-1].append(local_t2p_l23915_f3a7e7ae9b_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l23916_529c2c5a55_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l23916_529c2c5a55_7)
                    value_10 = value_9
                local_t2p_l23917_566ae6edc9_10 = value_10
                _roots.scopes[-1].append(local_t2p_l23917_566ae6edc9_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l23918_3bfc194996_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l23918_3bfc194996_11
                            value_14 = local_t2p_l23913_201036e8b7_0.get()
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
                                value_21 = local_t2p_l23915_f3a7e7ae9b_5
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
                                value_25 = local_t2p_l23918_3bfc194996_11
                                value_26 = value_25 + 1.0
                                local_t2p_l23918_3bfc194996_11 = value_26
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
                    local_t2p_l23919_a8cf181c6f_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_28 = local_t2p_l23919_a8cf181c6f_26
                            value_29 = local_t2p_l23913_201036e8b7_0.get()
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
                                value_36 = local_t2p_l23919_a8cf181c6f_26
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l23913_201036e8b7_0.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l23915_f3a7e7ae9b_5
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l23917_566ae6edc9_10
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
                                value_45 = local_t2p_l23919_a8cf181c6f_26
                                value_46 = value_45 + 1.0
                                local_t2p_l23919_a8cf181c6f_26 = value_46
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
                value_47 = local_t2p_l23917_566ae6edc9_10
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
def fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476(state, local_t2p_l23920_65de55d777_0):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476"
    global _linked_fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476 = True
    with state._heap.frame(state, (local_t2p_l23920_65de55d777_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l23921_e13cf57c65_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l23921_e13cf57c65_2)
                    value_5 = value_4
                local_t2p_l23922_3998b81375_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l23923_6fdd7fa9c0_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l23923_6fdd7fa9c0_7)
                    value_10 = value_9
                local_t2p_l23924_41b9ffdc06_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l23925_c5450c1fac_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l23925_c5450c1fac_11
                            value_14 = local_t2p_l23920_65de55d777_0.get()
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
                                value_21 = local_t2p_l23922_3998b81375_5.get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l23920_65de55d777_0.get()
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l23925_c5450c1fac_11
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
                                value_29 = _storage._copy_722c8d56560652(value_28, False)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("id")
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = value_22.capacity
                                try:
                                    value_22.cells.append(_Cell(value_32))
                                    value_34 = len(value_22.cells)
                                    value_22.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                                    if value_22.capacity != value_33:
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
                                value_35 = local_t2p_l23924_41b9ffdc06_10.get()
                                _stmt_stack[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                with _roots.heap.scope_context:
                                    try:
                                        value_37 = _Vector([], 0)
                                        local_t2p_l23926_e3f635c0c3_37 = _roots.bind(_Cell(value_37))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_39 = _roots.keep(local_t2p_l23926_e3f635c0c3_37)
                                    value_40 = value_39
                                value_41 = value_36.capacity
                                try:
                                    value_36.cells.append(_Cell(value_40))
                                    value_42 = len(value_36.cells)
                                    value_36.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                                    if value_36.capacity != value_41:
                                        value_36.owner = object()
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
                                value_43 = local_t2p_l23925_c5450c1fac_11
                                value_44 = value_43 + 1.0
                                local_t2p_l23925_c5450c1fac_11 = value_44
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
                    local_t2p_l23927_62f74edd0f_44 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_46 = local_t2p_l23927_62f74edd0f_44
                            value_47 = local_t2p_l23920_65de55d777_0.get()
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            value_49 = len(value_48.cells)
                            value_50 = int(value_49) & ((1 << 64) - 1)
                            value_51 = float(value_50)
                            value_52 = value_46 < value_51
                            value_53 = value_52
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_53:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_54 = local_t2p_l23920_65de55d777_0.get()
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    value_56 = local_t2p_l23927_62f74edd0f_44
                                    value_57 = value_56
                                    if math.isnan(value_57):
                                        value_57 = 0
                                    elif math.isinf(value_57):
                                        value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                                    else:
                                        value_57 = int(value_57)
                                    value_58 = int(value_57) & ((1 << 64) - 1)
                                    if value_58 < 0 or value_58 >= len(value_55.cells):
                                        raise PortableFault(1, None)
                                    value_59 = value_55.cells[value_58].get()
                                    value_60 = _storage._copy_722c8d56560652(value_59, False)
                                    local_t2p_l23928_788682334e_60 = _roots.bind(_Cell(value_60))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_62 = local_t2p_l23927_62f74edd0f_44
                                    local_t2p_l23929_f089b84334_62 = value_62
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_64 = local_t2p_l23928_788682334e_60.get()
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _storage._copy_722c8d56560652(value_64, False)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell("before")
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69)
                                    if value_70:
                                        def value_71():
                                            nonlocal local_t2p_l23927_62f74edd0f_44, local_t2p_l23929_f089b84334_62
                                            with _roots.heap.statement_context:
                                                value_72 = local_t2p_l23928_788682334e_60.get()
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _storage._copy_722c8d56560652(value_72, False)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = _Cell(value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell("before")
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, value_75)
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = _Cell(value_76)
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = local_t2p_l23922_3998b81375_5.get()
                                                _stmt_stack[-1].append(value_78)
                                                value_79 = _Cell(value_78)
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = local_t2p_l23924_41b9ffdc06_10.get()
                                                _stmt_stack[-1].append(value_80)
                                                value_81 = _Cell(value_80)
                                                _stmt_stack[-1].append(value_81)
                                                value_82 = local_t2p_l23929_f089b84334_62
                                                value_83 = _Cell(value_82)
                                                _stmt_stack[-1].append(value_83)
                                                def value_84(capture0, capture1, capture2):
                                                    def invoke(argument3):
                                                        return fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2(state, capture0, capture1, capture2, _Cell(argument3))
                                                    def clone():
                                                        value_85 = capture0.get()
                                                        value_86 = _Cell(value_85)
                                                        value_87 = capture1.get()
                                                        value_88 = _Cell(value_87)
                                                        value_89 = capture2.get()
                                                        value_90 = _Cell(value_89)
                                                        return value_84(value_86, value_88, value_90)
                                                    return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2), (state, capture0, capture1, capture2,))
                                                value_91 = _roots.keep(value_84(value_79, value_81, value_83))
                                                value_92 = _Cell(value_91)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_77, value_92)
                                        value_71()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_94 = local_t2p_l23928_788682334e_60.get()
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _storage._copy_722c8d56560652(value_94, False)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell("after")
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99)
                                    if value_100:
                                        def value_101():
                                            nonlocal local_t2p_l23927_62f74edd0f_44, local_t2p_l23929_f089b84334_62
                                            with _roots.heap.statement_context:
                                                value_102 = local_t2p_l23928_788682334e_60.get()
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = _storage._copy_722c8d56560652(value_102, False)
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = _Cell(value_103)
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = _Cell("after")
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_104, value_105)
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = _Cell(value_106)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = local_t2p_l23922_3998b81375_5.get()
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = _Cell(value_108)
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = local_t2p_l23924_41b9ffdc06_10.get()
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = _Cell(value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = local_t2p_l23929_f089b84334_62
                                                value_113 = _Cell(value_112)
                                                _stmt_stack[-1].append(value_113)
                                                def value_114(capture0, capture1, capture2):
                                                    def invoke(argument3):
                                                        return fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470(state, capture0, capture1, capture2, _Cell(argument3))
                                                    def clone():
                                                        value_115 = capture0.get()
                                                        value_116 = _Cell(value_115)
                                                        value_117 = capture1.get()
                                                        value_118 = _Cell(value_117)
                                                        value_119 = capture2.get()
                                                        value_120 = _Cell(value_119)
                                                        return value_114(value_116, value_118, value_120)
                                                    return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470), (state, capture0, capture1, capture2,))
                                                value_121 = _roots.keep(value_114(value_109, value_111, value_113))
                                                value_122 = _Cell(value_121)
                                                _stmt_stack[-1].append(value_122)
                                                value_123 = fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_107, value_122)
                                        value_101()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_124 = local_t2p_l23927_62f74edd0f_44
                                value_125 = value_124 + 1.0
                                local_t2p_l23927_62f74edd0f_44 = value_125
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
                value_126 = local_t2p_l23924_41b9ffdc06_10.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = fn_t2p_rt_electron_menu_order_ts_topologica_9781b6ba0d(state, value_127)
                _stmt_stack[-1].append(value_128)
                local_t2p_l23930_6766180be5_128 = value_128
                _roots.scopes[-1].append(local_t2p_l23930_6766180be5_128)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_130 = _Vector([], 0)
                        local_t2p_l23931_c8dcbf6064_130 = _roots.bind(_Cell(value_130))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_132 = _roots.keep(local_t2p_l23931_c8dcbf6064_130)
                    value_133 = value_132
                local_t2p_l23932_b600a8decb_133 = value_133
                _roots.scopes[-1].append(local_t2p_l23932_b600a8decb_133)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l23933_215ccc3639_134 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_136 = local_t2p_l23933_215ccc3639_134
                            value_137 = local_t2p_l23930_6766180be5_128
                            if value_137 is None:
                                raise PortableFault(1, None)
                            value_138 = value_137.get()
                            value_139 = len(value_138.cells)
                            value_140 = int(value_139) & ((1 << 64) - 1)
                            value_141 = float(value_140)
                            value_142 = value_136 < value_141
                            value_143 = value_142
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_143:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_144 = local_t2p_l23932_b600a8decb_133
                                if value_144 is None:
                                    raise PortableFault(1, None)
                                value_145 = value_144.get()
                                _stmt_stack[-1].append(value_145)
                                value_146 = local_t2p_l23920_65de55d777_0.get()
                                _stmt_stack[-1].append(value_146)
                                if value_146 is None:
                                    raise PortableFault(1, None)
                                value_147 = value_146.get()
                                _stmt_stack[-1].append(value_147)
                                value_148 = local_t2p_l23930_6766180be5_128
                                if value_148 is None:
                                    raise PortableFault(1, None)
                                value_149 = value_148.get()
                                _stmt_stack[-1].append(value_149)
                                value_150 = local_t2p_l23933_215ccc3639_134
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
                                value_154 = value_153
                                if math.isnan(value_154):
                                    value_154 = 0
                                elif math.isinf(value_154):
                                    value_154 = ((1 << 64) - 1) if value_154 > 0 else 0
                                else:
                                    value_154 = int(value_154)
                                value_155 = int(value_154) & ((1 << 64) - 1)
                                if value_155 < 0 or value_155 >= len(value_147.cells):
                                    raise PortableFault(1, None)
                                value_156 = value_147.cells[value_155].get()
                                _stmt_stack[-1].append(value_156)
                                value_157 = _storage._copy_722c8d56560652(value_156, False)
                                _stmt_stack[-1].append(value_157)
                                value_158 = value_145.capacity
                                try:
                                    value_145.cells.append(_Cell(value_157))
                                    value_159 = len(value_145.cells)
                                    value_145.capacity = value_158 if value_159 <= value_158 else max(value_159, max(1, value_158 * 2))
                                    if value_145.capacity != value_158:
                                        value_145.owner = object()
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
                                value_160 = local_t2p_l23933_215ccc3639_134
                                value_161 = value_160 + 1.0
                                local_t2p_l23933_215ccc3639_134 = value_161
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
                value_162 = local_t2p_l23932_b600a8decb_133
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

_linked_fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a = False
def fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a(state, local_t2p_l23934_a599728038_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a"
    global _linked_fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a = True
    with state._heap.frame(state, (local_t2p_l23934_a599728038_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l23935_5c621c8fe1_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l23935_5c621c8fe1_1
                            value_4 = local_t2p_l23934_a599728038_0.get()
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
                                    value_11 = local_t2p_l23934_a599728038_0.get()
                                    if value_11 is None:
                                        raise PortableFault(1, None)
                                    value_12 = value_11.get()
                                    value_13 = local_t2p_l23935_5c621c8fe1_1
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
                                    local_t2p_l23936_0cb592bcdd_16 = _roots.bind(_Cell(value_16))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l23937_8a0b5c241e_17 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_19 = local_t2p_l23937_8a0b5c241e_17
                                                value_20 = local_t2p_l23936_0cb592bcdd_16.get()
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
                                                    nonlocal local_t2p_l23935_5c621c8fe1_1, local_t2p_l23937_8a0b5c241e_17
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_28 = local_t2p_l23936_0cb592bcdd_16.get()
                                                            if value_28 is None:
                                                                raise PortableFault(1, None)
                                                            value_29 = value_28.get()
                                                            value_30 = local_t2p_l23937_8a0b5c241e_17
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
                                                            value_34 = _storage._copy_722c8d56560652(value_33, False)
                                                            local_t2p_l23938_34f18596e6_34 = value_34
                                                            _roots.scopes[-1].append(local_t2p_l23938_34f18596e6_34)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_36 = _Vector([], 0)
                                                                    local_t2p_l23939_14b1c8ec3a_36 = _roots.bind(_Cell(value_36))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_38 = _roots.keep(local_t2p_l23939_14b1c8ec3a_36)
                                                                value_39 = value_38
                                                            local_t2p_l23940_5b6421a56b_39 = value_39
                                                            _roots.scopes[-1].append(local_t2p_l23940_5b6421a56b_39)
                                                        with _roots.heap.statement_context:
                                                            value_41 = local_t2p_l23938_34f18596e6_34
                                                            value_42 = _storage._copy_722c8d56560652(value_41, False)
                                                            _stmt_stack[-1].append(value_42)
                                                            value_43 = _Cell(value_42)
                                                            _stmt_stack[-1].append(value_43)
                                                            value_44 = _Cell("before")
                                                            _stmt_stack[-1].append(value_44)
                                                            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, value_44)
                                                            _stmt_stack[-1].append(value_45)
                                                            local_t2p_l23941_8c8641121d_45 = _roots.bind(_Cell(value_45))
                                                        with _roots.heap.statement_context:
                                                            value_47 = local_t2p_l23941_8c8641121d_45.get()
                                                            _stmt_stack[-1].append(value_47)
                                                            value_48 = _storage._copy_722c8d56560652(value_47, False)
                                                            _stmt_stack[-1].append(value_48)
                                                            value_49 = _Cell(value_48)
                                                            _stmt_stack[-1].append(value_49)
                                                            value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49)
                                                            value_51 = not (value_50)
                                                            if value_51:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_52 = _Vector([], 0)
                                                                            local_t2p_l23942_4835c95764_52 = _roots.bind(_Cell(value_52))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_54 = _roots.keep(local_t2p_l23942_4835c95764_52)
                                                                        value_55 = value_54
                                                                    value_56 = _Cell(value_55)
                                                                    _stmt_stack[-1].append(value_56)
                                                                    value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_56)
                                                                    _stmt_stack[-1].append(value_57)
                                                                    local_t2p_l23941_8c8641121d_45.value = _storage._store_722c8d56560652(local_t2p_l23941_8c8641121d_45.value, value_57)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_58 = local_t2p_l23941_8c8641121d_45.get()
                                                            _stmt_stack[-1].append(value_58)
                                                            value_59 = _storage._copy_722c8d56560652(value_58, False)
                                                            _stmt_stack[-1].append(value_59)
                                                            value_60 = _Cell(value_59)
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = local_t2p_l23940_5b6421a56b_39
                                                            value_62 = _Cell(value_61)
                                                            _stmt_stack[-1].append(value_62)
                                                            def value_63(capture0):
                                                                def invoke(argument1):
                                                                    return fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f(state, capture0, _Cell(argument1))
                                                                def clone():
                                                                    value_64 = capture0.get()
                                                                    value_65 = _Cell(value_64)
                                                                    return value_63(value_65)
                                                                return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f), (state, capture0,))
                                                            value_66 = _roots.keep(value_63(value_62))
                                                            value_67 = _Cell(value_66)
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_60, value_67)
                                                        with _roots.heap.statement_context:
                                                            value_69 = local_t2p_l23938_34f18596e6_34
                                                            value_70 = _storage._copy_722c8d56560652(value_69, False)
                                                            _stmt_stack[-1].append(value_70)
                                                            value_71 = _Cell(value_70)
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = _Cell("after")
                                                            _stmt_stack[-1].append(value_72)
                                                            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, value_72)
                                                            _stmt_stack[-1].append(value_73)
                                                            local_t2p_l23943_73c0548f6c_73 = _roots.bind(_Cell(value_73))
                                                        with _roots.heap.statement_context:
                                                            value_75 = local_t2p_l23943_73c0548f6c_73.get()
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = _storage._copy_722c8d56560652(value_75, False)
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = _Cell(value_76)
                                                            _stmt_stack[-1].append(value_77)
                                                            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_77)
                                                            value_79 = not (value_78)
                                                            if value_79:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_80 = _Vector([], 0)
                                                                            local_t2p_l23944_21c2cbbc6b_80 = _roots.bind(_Cell(value_80))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_82 = _roots.keep(local_t2p_l23944_21c2cbbc6b_80)
                                                                        value_83 = value_82
                                                                    value_84 = _Cell(value_83)
                                                                    _stmt_stack[-1].append(value_84)
                                                                    value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_84)
                                                                    _stmt_stack[-1].append(value_85)
                                                                    local_t2p_l23943_73c0548f6c_73.value = _storage._store_722c8d56560652(local_t2p_l23943_73c0548f6c_73.value, value_85)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_86 = local_t2p_l23943_73c0548f6c_73.get()
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = _storage._copy_722c8d56560652(value_86, False)
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = _Cell(value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = local_t2p_l23940_5b6421a56b_39
                                                            value_90 = _Cell(value_89)
                                                            _stmt_stack[-1].append(value_90)
                                                            def value_91(capture0):
                                                                def invoke(argument1):
                                                                    return fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9(state, capture0, _Cell(argument1))
                                                                def clone():
                                                                    value_92 = capture0.get()
                                                                    value_93 = _Cell(value_92)
                                                                    return value_91(value_93)
                                                                return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9), (state, capture0,))
                                                            value_94 = _roots.keep(value_91(value_90))
                                                            value_95 = _Cell(value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_88, value_95)
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l23945_862d6b08ec_96 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_98 = local_t2p_l23945_862d6b08ec_96
                                                                        value_99 = local_t2p_l23940_5b6421a56b_39
                                                                        if value_99 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_100 = value_99.get()
                                                                        value_101 = len(value_100.cells)
                                                                        value_102 = int(value_101) & ((1 << 64) - 1)
                                                                        value_103 = float(value_102)
                                                                        value_104 = value_98 < value_103
                                                                        value_105 = value_104
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_105:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_106 = local_t2p_l23934_a599728038_0.get()
                                                                            _stmt_stack[-1].append(value_106)
                                                                            value_107 = _Cell(value_106)
                                                                            _stmt_stack[-1].append(value_107)
                                                                            value_108 = local_t2p_l23940_5b6421a56b_39
                                                                            if value_108 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_109 = value_108.get()
                                                                            _stmt_stack[-1].append(value_109)
                                                                            value_110 = local_t2p_l23945_862d6b08ec_96
                                                                            value_111 = value_110
                                                                            if math.isnan(value_111):
                                                                                value_111 = 0
                                                                            elif math.isinf(value_111):
                                                                                value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                                                                            else:
                                                                                value_111 = int(value_111)
                                                                            value_112 = int(value_111) & ((1 << 64) - 1)
                                                                            if value_112 < 0 or value_112 >= len(value_109.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_113 = value_109.cells[value_112].get()
                                                                            _stmt_stack[-1].append(value_113)
                                                                            value_114 = _storage._copy_722c8d56560652(value_113, False)
                                                                            _stmt_stack[-1].append(value_114)
                                                                            value_115 = _Cell(value_114)
                                                                            _stmt_stack[-1].append(value_115)
                                                                            value_116 = local_t2p_l23935_5c621c8fe1_1
                                                                            value_117 = _Cell(value_116)
                                                                            _stmt_stack[-1].append(value_117)
                                                                            value_118 = fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da(state, value_107, value_115, value_117)
                                                                            local_t2p_l23946_092f260d7a_118 = value_118
                                                                        with _roots.heap.statement_context:
                                                                            value_120 = local_t2p_l23946_092f260d7a_118
                                                                            value_121 = value_120 >= 0.0
                                                                            if value_121:
                                                                                with _roots.heap.statement_context:
                                                                                    try:
                                                                                        local_t2p_l23947_8f68a33d56_121 = 0.0
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        while True:
                                                                                            try:
                                                                                                value_123 = local_t2p_l23947_8f68a33d56_121
                                                                                                value_124 = local_t2p_l23936_0cb592bcdd_16.get()
                                                                                                if value_124 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_125 = value_124.get()
                                                                                                value_126 = len(value_125.cells)
                                                                                                value_127 = int(value_126) & ((1 << 64) - 1)
                                                                                                value_128 = float(value_127)
                                                                                                value_129 = value_123 < value_128
                                                                                                value_130 = value_129
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            if not value_130:
                                                                                                break
                                                                                            try:
                                                                                                def value_131():
                                                                                                    nonlocal local_t2p_l23935_5c621c8fe1_1, local_t2p_l23937_8a0b5c241e_17, local_t2p_l23945_862d6b08ec_96, local_t2p_l23946_092f260d7a_118, local_t2p_l23947_8f68a33d56_121
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_132 = local_t2p_l23934_a599728038_0.get()
                                                                                                        _stmt_stack[-1].append(value_132)
                                                                                                        if value_132 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_133 = value_132.get()
                                                                                                        _stmt_stack[-1].append(value_133)
                                                                                                        value_134 = local_t2p_l23946_092f260d7a_118
                                                                                                        value_135 = value_134
                                                                                                        if math.isnan(value_135):
                                                                                                            value_135 = 0
                                                                                                        elif math.isinf(value_135):
                                                                                                            value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                                                                                                        else:
                                                                                                            value_135 = int(value_135)
                                                                                                        value_136 = int(value_135) & ((1 << 64) - 1)
                                                                                                        if value_136 < 0 or value_136 >= len(value_133.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_137 = value_133.cells[value_136].get()
                                                                                                        _stmt_stack[-1].append(value_137)
                                                                                                        if value_137 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_138 = value_137.get()
                                                                                                        _stmt_stack[-1].append(value_138)
                                                                                                        value_139 = local_t2p_l23936_0cb592bcdd_16.get()
                                                                                                        _stmt_stack[-1].append(value_139)
                                                                                                        if value_139 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_140 = value_139.get()
                                                                                                        _stmt_stack[-1].append(value_140)
                                                                                                        value_141 = local_t2p_l23947_8f68a33d56_121
                                                                                                        value_142 = value_141
                                                                                                        if math.isnan(value_142):
                                                                                                            value_142 = 0
                                                                                                        elif math.isinf(value_142):
                                                                                                            value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                                                                                        else:
                                                                                                            value_142 = int(value_142)
                                                                                                        value_143 = int(value_142) & ((1 << 64) - 1)
                                                                                                        if value_143 < 0 or value_143 >= len(value_140.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_144 = value_140.cells[value_143].get()
                                                                                                        _stmt_stack[-1].append(value_144)
                                                                                                        value_145 = _storage._copy_722c8d56560652(value_144, False)
                                                                                                        _stmt_stack[-1].append(value_145)
                                                                                                        value_146 = value_138.capacity
                                                                                                        try:
                                                                                                            value_138.cells.append(_Cell(value_145))
                                                                                                            value_147 = len(value_138.cells)
                                                                                                            value_138.capacity = value_146 if value_147 <= value_146 else max(value_147, max(1, value_146 * 2))
                                                                                                            if value_138.capacity != value_146:
                                                                                                                value_138.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                                value_131()
                                                                                            except _Continue:
                                                                                                pass
                                                                                            except _Break:
                                                                                                break
                                                                                            try:
                                                                                                def value_148():
                                                                                                    nonlocal local_t2p_l23935_5c621c8fe1_1, local_t2p_l23937_8a0b5c241e_17, local_t2p_l23945_862d6b08ec_96, local_t2p_l23946_092f260d7a_118, local_t2p_l23947_8f68a33d56_121
                                                                                                    try:
                                                                                                        value_149 = local_t2p_l23947_8f68a33d56_121
                                                                                                        value_150 = value_149 + 1.0
                                                                                                        local_t2p_l23947_8f68a33d56_121 = value_150
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                value_148()
                                                                                            except _Continue:
                                                                                                continue
                                                                                            except _Break:
                                                                                                break
                                                                                with _roots.heap.statement_context:
                                                                                    try:
                                                                                        value_151 = local_t2p_l23935_5c621c8fe1_1
                                                                                        local_t2p_l23948_78a3d5b7c8_151 = value_151
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        while True:
                                                                                            try:
                                                                                                value_153 = local_t2p_l23948_78a3d5b7c8_151
                                                                                                value_154 = value_153 + 1.0
                                                                                                value_155 = local_t2p_l23934_a599728038_0.get()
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
                                                                                                def value_162():
                                                                                                    nonlocal local_t2p_l23935_5c621c8fe1_1, local_t2p_l23937_8a0b5c241e_17, local_t2p_l23945_862d6b08ec_96, local_t2p_l23946_092f260d7a_118, local_t2p_l23948_78a3d5b7c8_151
                                                                                                    try:
                                                                                                        value_163 = None
                                                                                                        try:
                                                                                                            value_165 = local_t2p_l23934_a599728038_0.get()
                                                                                                            if value_165 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_166 = value_165.get()
                                                                                                            value_164 = value_166
                                                                                                        except PortableFault as value_167:
                                                                                                            value_163 = value_167
                                                                                                            value_164 = None
                                                                                                        value_168 = local_t2p_l23948_78a3d5b7c8_151
                                                                                                        value_169 = value_168
                                                                                                        if math.isnan(value_169):
                                                                                                            value_169 = 0
                                                                                                        elif math.isinf(value_169):
                                                                                                            value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                                                                                        else:
                                                                                                            value_169 = int(value_169)
                                                                                                        value_170 = int(value_169) & ((1 << 64) - 1)
                                                                                                        value_171 = local_t2p_l23934_a599728038_0.get()
                                                                                                        if value_171 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_172 = value_171.get()
                                                                                                        value_173 = local_t2p_l23948_78a3d5b7c8_151
                                                                                                        value_174 = value_173 + 1.0
                                                                                                        value_175 = value_174
                                                                                                        if math.isnan(value_175):
                                                                                                            value_175 = 0
                                                                                                        elif math.isinf(value_175):
                                                                                                            value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
                                                                                                        else:
                                                                                                            value_175 = int(value_175)
                                                                                                        value_176 = int(value_175) & ((1 << 64) - 1)
                                                                                                        if value_176 < 0 or value_176 >= len(value_172.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_177 = value_172.cells[value_176].get()
                                                                                                        if value_163 is not None:
                                                                                                            raise value_163
                                                                                                        if value_170 < 0 or value_170 >= len(value_164.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_164.cells[value_170].value = value_177
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                value_162()
                                                                                            except _Continue:
                                                                                                pass
                                                                                            except _Break:
                                                                                                break
                                                                                            try:
                                                                                                def value_178():
                                                                                                    nonlocal local_t2p_l23935_5c621c8fe1_1, local_t2p_l23937_8a0b5c241e_17, local_t2p_l23945_862d6b08ec_96, local_t2p_l23946_092f260d7a_118, local_t2p_l23948_78a3d5b7c8_151
                                                                                                    try:
                                                                                                        value_179 = local_t2p_l23948_78a3d5b7c8_151
                                                                                                        value_180 = value_179 + 1.0
                                                                                                        local_t2p_l23948_78a3d5b7c8_151 = value_180
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                value_178()
                                                                                            except _Continue:
                                                                                                continue
                                                                                            except _Break:
                                                                                                break
                                                                                with _roots.heap.statement_context:
                                                                                    value_181 = local_t2p_l23934_a599728038_0.get()
                                                                                    _stmt_stack[-1].append(value_181)
                                                                                    if value_181 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_182 = value_181.get()
                                                                                    _stmt_stack[-1].append(value_182)
                                                                                    value_183 = len(value_182.cells)
                                                                                    value_184 = int(value_183) & ((1 << 64) - 1)
                                                                                    value_185 = value_184 > 0
                                                                                    if value_185:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_186 = local_t2p_l23934_a599728038_0.get()
                                                                                            _stmt_stack[-1].append(value_186)
                                                                                            value_187 = local_t2p_l23934_a599728038_0.get()
                                                                                            _stmt_stack[-1].append(value_187)
                                                                                            if value_187 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_188 = value_187.get()
                                                                                            _stmt_stack[-1].append(value_188)
                                                                                            value_189 = len(value_188.cells)
                                                                                            value_190 = int(value_189) & ((1 << 64) - 1)
                                                                                            value_191 = value_190 - 1
                                                                                            value_192 = int(value_191) & ((1 << 64) - 1)
                                                                                            if value_186 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_193 = value_186.get()
                                                                                            _stmt_stack[-1].append(value_193)
                                                                                            if value_192 < 0 or value_192 > len(value_193.cells):
                                                                                                raise PortableFault(1, None)
                                                                                            for value_194 in value_193.cells[value_192:]:
                                                                                                value_194.clear()
                                                                                            del value_193.cells[value_192:]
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
                                                                            value_195 = local_t2p_l23945_862d6b08ec_96
                                                                            value_196 = value_195 + 1.0
                                                                            local_t2p_l23945_862d6b08ec_96 = value_196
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
                                                def value_197():
                                                    nonlocal local_t2p_l23935_5c621c8fe1_1, local_t2p_l23937_8a0b5c241e_17
                                                    try:
                                                        value_198 = local_t2p_l23937_8a0b5c241e_17
                                                        value_199 = value_198 + 1.0
                                                        local_t2p_l23937_8a0b5c241e_17 = value_199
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_200 = local_t2p_l23935_5c621c8fe1_1
                                value_201 = value_200 + 1.0
                                local_t2p_l23935_5c621c8fe1_1 = value_201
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
def fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3(state, local_t2p_l23949_f928e987fd_0):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3"
    global _linked_fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3 = True
    with state._heap.frame(state, (local_t2p_l23949_f928e987fd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l23950_4adf168b88_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l23950_4adf168b88_2)
                    value_5 = value_4
                local_t2p_l23951_5db54d6eb3_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l23952_2366616276_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l23952_2366616276_6
                            value_9 = local_t2p_l23949_f928e987fd_0.get()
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
                                value_16 = local_t2p_l23951_5db54d6eb3_5.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                with _roots.heap.scope_context:
                                    try:
                                        value_18 = _Vector([], 0)
                                        local_t2p_l23953_ce3bd3491e_18 = _roots.bind(_Cell(value_18))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_20 = _roots.keep(local_t2p_l23953_ce3bd3491e_18)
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
                                value_24 = local_t2p_l23952_2366616276_6
                                value_25 = value_24 + 1.0
                                local_t2p_l23952_2366616276_6 = value_25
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
                    local_t2p_l23954_1ff25c7cf3_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l23954_1ff25c7cf3_25
                            value_28 = local_t2p_l23949_f928e987fd_0.get()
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
                                    value_35 = local_t2p_l23949_f928e987fd_0.get()
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    value_37 = local_t2p_l23954_1ff25c7cf3_25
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
                                    local_t2p_l23955_43121ae093_40 = _roots.bind(_Cell(value_40))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_42 = local_t2p_l23954_1ff25c7cf3_25
                                    local_t2p_l23956_7f1cc5c03b_42 = value_42
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l23957_93d0e13559_43 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l23958_51b71203d6_44 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_46 = local_t2p_l23958_51b71203d6_44
                                                value_47 = local_t2p_l23955_43121ae093_40.get()
                                                if value_47 is None:
                                                    raise PortableFault(1, None)
                                                value_48 = value_47.get()
                                                value_49 = len(value_48.cells)
                                                value_50 = int(value_49) & ((1 << 64) - 1)
                                                value_51 = float(value_50)
                                                value_52 = value_46 < value_51
                                                value_53 = value_52
                                                if value_52:
                                                    value_54 = local_t2p_l23957_93d0e13559_43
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
                                                    nonlocal local_t2p_l23954_1ff25c7cf3_25, local_t2p_l23956_7f1cc5c03b_42, local_t2p_l23957_93d0e13559_43, local_t2p_l23958_51b71203d6_44
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_58 = local_t2p_l23955_43121ae093_40.get()
                                                            if value_58 is None:
                                                                raise PortableFault(1, None)
                                                            value_59 = value_58.get()
                                                            value_60 = local_t2p_l23958_51b71203d6_44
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
                                                            value_64 = _storage._copy_722c8d56560652(value_63, False)
                                                            local_t2p_l23959_ae88ded1ef_64 = value_64
                                                            _roots.scopes[-1].append(local_t2p_l23959_ae88ded1ef_64)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_66 = local_t2p_l23959_ae88ded1ef_64
                                                            value_67 = _storage._copy_722c8d56560652(value_66, False)
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = _Cell(value_67)
                                                            _stmt_stack[-1].append(value_68)
                                                            value_69 = _Cell("beforeGroupContaining")
                                                            _stmt_stack[-1].append(value_69)
                                                            value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, value_69)
                                                            _stmt_stack[-1].append(value_70)
                                                            value_71 = _Cell(value_70)
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71)
                                                            if value_72:
                                                                with _roots.heap.statement_context:
                                                                    value_73 = local_t2p_l23959_ae88ded1ef_64
                                                                    value_74 = _storage._copy_722c8d56560652(value_73, False)
                                                                    _stmt_stack[-1].append(value_74)
                                                                    value_75 = _Cell(value_74)
                                                                    _stmt_stack[-1].append(value_75)
                                                                    value_76 = _Cell("beforeGroupContaining")
                                                                    _stmt_stack[-1].append(value_76)
                                                                    value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, value_76)
                                                                    _stmt_stack[-1].append(value_77)
                                                                    value_78 = _Cell(value_77)
                                                                    _stmt_stack[-1].append(value_78)
                                                                    value_79 = local_t2p_l23949_f928e987fd_0.get()
                                                                    _stmt_stack[-1].append(value_79)
                                                                    value_80 = _Cell(value_79)
                                                                    _stmt_stack[-1].append(value_80)
                                                                    value_81 = local_t2p_l23951_5db54d6eb3_5.get()
                                                                    _stmt_stack[-1].append(value_81)
                                                                    value_82 = _Cell(value_81)
                                                                    _stmt_stack[-1].append(value_82)
                                                                    value_83 = local_t2p_l23956_7f1cc5c03b_42
                                                                    value_84 = _Cell(value_83)
                                                                    _stmt_stack[-1].append(value_84)
                                                                    def value_85(capture0, capture1, capture2):
                                                                        def invoke(argument3):
                                                                            return fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868(state, capture0, capture1, capture2, _Cell(argument3))
                                                                        def clone():
                                                                            value_86 = capture0.get()
                                                                            value_87 = _Cell(value_86)
                                                                            value_88 = capture1.get()
                                                                            value_89 = _Cell(value_88)
                                                                            value_90 = capture2.get()
                                                                            value_91 = _Cell(value_90)
                                                                            return value_85(value_87, value_89, value_91)
                                                                        return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868), (state, capture0, capture1, capture2,))
                                                                    value_92 = _roots.keep(value_85(value_80, value_82, value_84))
                                                                    value_93 = _Cell(value_92)
                                                                    _stmt_stack[-1].append(value_93)
                                                                    value_94 = fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80(state, value_78, value_93)
                                                                    local_t2p_l23957_93d0e13559_43 = value_94
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_95 = local_t2p_l23957_93d0e13559_43
                                                            value_96 = not (value_95)
                                                            value_97 = value_96
                                                            if value_96:
                                                                value_98 = local_t2p_l23959_ae88ded1ef_64
                                                                value_99 = _storage._copy_722c8d56560652(value_98, False)
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = _Cell(value_99)
                                                                _stmt_stack[-1].append(value_100)
                                                                value_101 = _Cell("afterGroupContaining")
                                                                _stmt_stack[-1].append(value_101)
                                                                value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_100, value_101)
                                                                _stmt_stack[-1].append(value_102)
                                                                value_103 = _Cell(value_102)
                                                                _stmt_stack[-1].append(value_103)
                                                                value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103)
                                                                value_97 = value_104
                                                            if value_97:
                                                                with _roots.heap.statement_context:
                                                                    value_105 = local_t2p_l23959_ae88ded1ef_64
                                                                    value_106 = _storage._copy_722c8d56560652(value_105, False)
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = _Cell(value_106)
                                                                    _stmt_stack[-1].append(value_107)
                                                                    value_108 = _Cell("afterGroupContaining")
                                                                    _stmt_stack[-1].append(value_108)
                                                                    value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_107, value_108)
                                                                    _stmt_stack[-1].append(value_109)
                                                                    value_110 = _Cell(value_109)
                                                                    _stmt_stack[-1].append(value_110)
                                                                    value_111 = local_t2p_l23949_f928e987fd_0.get()
                                                                    _stmt_stack[-1].append(value_111)
                                                                    value_112 = _Cell(value_111)
                                                                    _stmt_stack[-1].append(value_112)
                                                                    value_113 = local_t2p_l23951_5db54d6eb3_5.get()
                                                                    _stmt_stack[-1].append(value_113)
                                                                    value_114 = _Cell(value_113)
                                                                    _stmt_stack[-1].append(value_114)
                                                                    value_115 = local_t2p_l23956_7f1cc5c03b_42
                                                                    value_116 = _Cell(value_115)
                                                                    _stmt_stack[-1].append(value_116)
                                                                    def value_117(capture0, capture1, capture2):
                                                                        def invoke(argument3):
                                                                            return fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb(state, capture0, capture1, capture2, _Cell(argument3))
                                                                        def clone():
                                                                            value_118 = capture0.get()
                                                                            value_119 = _Cell(value_118)
                                                                            value_120 = capture1.get()
                                                                            value_121 = _Cell(value_120)
                                                                            value_122 = capture2.get()
                                                                            value_123 = _Cell(value_122)
                                                                            return value_117(value_119, value_121, value_123)
                                                                        return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb), (state, capture0, capture1, capture2,))
                                                                    value_124 = _roots.keep(value_117(value_112, value_114, value_116))
                                                                    value_125 = _Cell(value_124)
                                                                    _stmt_stack[-1].append(value_125)
                                                                    value_126 = fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80(state, value_110, value_125)
                                                                    local_t2p_l23957_93d0e13559_43 = value_126
                                                            else:
                                                                pass
                                                value_57()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_127():
                                                    nonlocal local_t2p_l23954_1ff25c7cf3_25, local_t2p_l23956_7f1cc5c03b_42, local_t2p_l23957_93d0e13559_43, local_t2p_l23958_51b71203d6_44
                                                    try:
                                                        value_128 = local_t2p_l23958_51b71203d6_44
                                                        value_129 = value_128 + 1.0
                                                        local_t2p_l23958_51b71203d6_44 = value_129
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_127()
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
                                value_130 = local_t2p_l23954_1ff25c7cf3_25
                                value_131 = value_130 + 1.0
                                local_t2p_l23954_1ff25c7cf3_25 = value_131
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
                value_132 = local_t2p_l23951_5db54d6eb3_5.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = fn_t2p_rt_electron_menu_order_ts_topologica_9781b6ba0d(state, value_133)
                _stmt_stack[-1].append(value_134)
                local_t2p_l23960_8e0b5d3d0d_134 = value_134
                _roots.scopes[-1].append(local_t2p_l23960_8e0b5d3d0d_134)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_136 = _Vector([], 0)
                        local_t2p_l23961_c32ee58354_136 = _roots.bind(_Cell(value_136))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_138 = _roots.keep(local_t2p_l23961_c32ee58354_136)
                    value_139 = value_138
                local_t2p_l23962_b3998dbb0d_139 = value_139
                _roots.scopes[-1].append(local_t2p_l23962_b3998dbb0d_139)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l23963_1c22c1f528_140 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_142 = local_t2p_l23963_1c22c1f528_140
                            value_143 = local_t2p_l23960_8e0b5d3d0d_134
                            if value_143 is None:
                                raise PortableFault(1, None)
                            value_144 = value_143.get()
                            value_145 = len(value_144.cells)
                            value_146 = int(value_145) & ((1 << 64) - 1)
                            value_147 = float(value_146)
                            value_148 = value_142 < value_147
                            value_149 = value_148
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_149:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_150 = local_t2p_l23962_b3998dbb0d_139
                                if value_150 is None:
                                    raise PortableFault(1, None)
                                value_151 = value_150.get()
                                _stmt_stack[-1].append(value_151)
                                value_152 = local_t2p_l23949_f928e987fd_0.get()
                                _stmt_stack[-1].append(value_152)
                                if value_152 is None:
                                    raise PortableFault(1, None)
                                value_153 = value_152.get()
                                _stmt_stack[-1].append(value_153)
                                value_154 = local_t2p_l23960_8e0b5d3d0d_134
                                if value_154 is None:
                                    raise PortableFault(1, None)
                                value_155 = value_154.get()
                                _stmt_stack[-1].append(value_155)
                                value_156 = local_t2p_l23963_1c22c1f528_140
                                value_157 = value_156
                                if math.isnan(value_157):
                                    value_157 = 0
                                elif math.isinf(value_157):
                                    value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
                                else:
                                    value_157 = int(value_157)
                                value_158 = int(value_157) & ((1 << 64) - 1)
                                if value_158 < 0 or value_158 >= len(value_155.cells):
                                    raise PortableFault(1, None)
                                value_159 = value_155.cells[value_158].get()
                                value_160 = value_159
                                if math.isnan(value_160):
                                    value_160 = 0
                                elif math.isinf(value_160):
                                    value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                                else:
                                    value_160 = int(value_160)
                                value_161 = int(value_160) & ((1 << 64) - 1)
                                if value_161 < 0 or value_161 >= len(value_153.cells):
                                    raise PortableFault(1, None)
                                value_162 = value_153.cells[value_161].get()
                                _stmt_stack[-1].append(value_162)
                                value_163 = value_151.capacity
                                try:
                                    value_151.cells.append(_Cell(value_162))
                                    value_164 = len(value_151.cells)
                                    value_151.capacity = value_163 if value_164 <= value_163 else max(value_164, max(1, value_163 * 2))
                                    if value_151.capacity != value_163:
                                        value_151.owner = object()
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
                                value_165 = local_t2p_l23963_1c22c1f528_140
                                value_166 = value_165 + 1.0
                                local_t2p_l23963_1c22c1f528_140 = value_166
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
                value_167 = local_t2p_l23962_b3998dbb0d_139
                _roots.operands[0].append(value_167)
                return value_167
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
def fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e(state, local_t2p_l23964_1cca9b6652_0, local_t2p_l23965_52c664a6a2_1):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e"
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e = True
    with state._heap.frame(state, (local_t2p_l23964_1cca9b6652_0, local_t2p_l23965_52c664a6a2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23964_1cca9b6652_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l23965_52c664a6a2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_4, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_9 = _Vector([], 0)
                        local_t2p_l23966_fd34d6cb29_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l23966_fd34d6cb29_9)
                    value_12 = value_11
                local_t2p_l23967_552c12d511_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l23965_52c664a6a2_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("length")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_19)
                local_t2p_l23968_c66b1267b9_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l23969_d2e0bc5549_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_23 = local_t2p_l23969_d2e0bc5549_21
                            value_24 = local_t2p_l23968_c66b1267b9_20
                            value_25 = value_23 < value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_27 = local_t2p_l23965_52c664a6a2_1.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                with _roots.heap.scope_context:
                                    try:
                                        value_30 = local_t2p_l23969_d2e0bc5549_21
                                        local_t2p_l23970_e9f02c1c9f_30 = value_30
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_32 = local_t2p_l23970_e9f02c1c9f_30
                                    value_33 = value_32 == 0.0
                                    if value_33:
                                        value_34 = "0"
                                    else:
                                        value_35 = local_t2p_l23970_e9f02c1c9f_30
                                        value_36 = _roots.keep(_t2p_float_text(value_35, 64, "Decimal"))
                                        value_34 = value_36
                                    value_37 = _roots.keep(value_34)
                                value_38 = "" + value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_29, value_39)
                                if value_40:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_41 = local_t2p_l23965_52c664a6a2_1.get()
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = _storage._copy_722c8d56560652(value_41, False)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = _Cell(value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = local_t2p_l23969_d2e0bc5549_21
                                            value_45 = _Cell(value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_43, value_45)
                                            _stmt_stack[-1].append(value_46)
                                            local_t2p_l23971_adc23c37d9_46 = _roots.bind(_Cell(value_46))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_48 = local_t2p_l23971_adc23c37d9_46.get()
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _storage._copy_722c8d56560652(value_48, False)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0(state, value_50)
                                            if value_51:
                                                def value_52():
                                                    nonlocal local_t2p_l23968_c66b1267b9_20, local_t2p_l23969_d2e0bc5549_21
                                                    with _roots.heap.statement_context:
                                                        value_53 = local_t2p_l23967_552c12d511_12.get()
                                                        _stmt_stack[-1].append(value_53)
                                                        if value_53 is None:
                                                            raise PortableFault(1, None)
                                                        value_54 = value_53.get()
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = local_t2p_l23971_adc23c37d9_46.get()
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = _storage._copy_722c8d56560652(value_55, False)
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = value_54.capacity
                                                        try:
                                                            value_54.cells.append(_Cell(value_56))
                                                            value_58 = len(value_54.cells)
                                                            value_54.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
                                                            if value_54.capacity != value_57:
                                                                value_54.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_52()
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
                                value_59 = local_t2p_l23969_d2e0bc5549_21
                                value_60 = value_59 + 1.0
                                local_t2p_l23969_d2e0bc5549_21 = value_60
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
                value_61 = local_t2p_l23965_52c664a6a2_1.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _storage._copy_722c8d56560652(value_61, False)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("length")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_66)
                local_t2p_l23972_0f38d03a35_67 = value_67
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                                value_69 = _Vector([], 0)
                                local_t2p_l23973_32ac295794_69 = _roots.bind(_Cell(value_69))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_71 = _roots.keep(local_t2p_l23973_32ac295794_69)
                            value_72 = value_71
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _roots.keep(_Vector([value_73], 1))
                        local_t2p_l23974_daf01857d6_74 = _roots.bind(_Cell(value_74))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_76 = _roots.keep(local_t2p_l23974_daf01857d6_74)
                    value_77 = value_76
                local_t2p_l23975_509a75cd3f_77 = _roots.bind(_Cell(value_77))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l23976_01b9759d73_78 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_80 = local_t2p_l23976_01b9759d73_78
                            value_81 = local_t2p_l23972_0f38d03a35_67
                            value_82 = value_80 < value_81
                            value_83 = value_82
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_83:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_84 = local_t2p_l23965_52c664a6a2_1.get()
                                _stmt_stack[-1].append(value_84)
                                value_85 = _storage._copy_722c8d56560652(value_84, False)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                with _roots.heap.scope_context:
                                    try:
                                        value_87 = local_t2p_l23976_01b9759d73_78
                                        local_t2p_l23977_4c7cde5e3b_87 = value_87
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_89 = local_t2p_l23977_4c7cde5e3b_87
                                    value_90 = value_89 == 0.0
                                    if value_90:
                                        value_91 = "0"
                                    else:
                                        value_92 = local_t2p_l23977_4c7cde5e3b_87
                                        value_93 = _roots.keep(_t2p_float_text(value_92, 64, "Decimal"))
                                        value_91 = value_93
                                    value_94 = _roots.keep(value_91)
                                value_95 = "" + value_94
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_86, value_96)
                                if value_97:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_98 = local_t2p_l23965_52c664a6a2_1.get()
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = _storage._copy_722c8d56560652(value_98, False)
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = local_t2p_l23976_01b9759d73_78
                                            value_102 = _Cell(value_101)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_100, value_102)
                                            _stmt_stack[-1].append(value_103)
                                            local_t2p_l23978_21e76beac8_103 = _roots.bind(_Cell(value_103))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_105 = local_t2p_l23975_509a75cd3f_77.get()
                                            if value_105 is None:
                                                raise PortableFault(1, None)
                                            value_106 = value_105.get()
                                            value_107 = local_t2p_l23975_509a75cd3f_77.get()
                                            if value_107 is None:
                                                raise PortableFault(1, None)
                                            value_108 = value_107.get()
                                            value_109 = len(value_108.cells)
                                            value_110 = int(value_109) & ((1 << 64) - 1)
                                            value_111 = float(value_110)
                                            value_112 = value_111 - 1.0
                                            value_113 = value_112
                                            if math.isnan(value_113):
                                                value_113 = 0
                                            elif math.isinf(value_113):
                                                value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                                            else:
                                                value_113 = int(value_113)
                                            value_114 = int(value_113) & ((1 << 64) - 1)
                                            if value_114 < 0 or value_114 >= len(value_106.cells):
                                                raise PortableFault(1, None)
                                            value_115 = value_106.cells[value_114].get()
                                            local_t2p_l23979_927b3d44dd_115 = _roots.bind(_Cell(value_115))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_117 = local_t2p_l23978_21e76beac8_103.get()
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = _storage._copy_722c8d56560652(value_117, False)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = _Cell(value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0(state, value_119)
                                            if value_120:
                                                def value_121():
                                                    nonlocal local_t2p_l23968_c66b1267b9_20, local_t2p_l23972_0f38d03a35_67, local_t2p_l23976_01b9759d73_78
                                                    with _roots.heap.statement_context:
                                                        value_122 = local_t2p_l23979_927b3d44dd_115.get()
                                                        _stmt_stack[-1].append(value_122)
                                                        if value_122 is None:
                                                            raise PortableFault(1, None)
                                                        value_123 = value_122.get()
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = len(value_123.cells)
                                                        value_125 = int(value_124) & ((1 << 64) - 1)
                                                        value_126 = float(value_125)
                                                        value_127 = value_126 > 0.0
                                                        if value_127:
                                                            with _roots.heap.statement_context:
                                                                value_128 = local_t2p_l23975_509a75cd3f_77.get()
                                                                _stmt_stack[-1].append(value_128)
                                                                if value_128 is None:
                                                                    raise PortableFault(1, None)
                                                                value_129 = value_128.get()
                                                                _stmt_stack[-1].append(value_129)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_130 = _Vector([], 0)
                                                                        local_t2p_l23980_b7f7d66c03_130 = _roots.bind(_Cell(value_130))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_132 = _roots.keep(local_t2p_l23980_b7f7d66c03_130)
                                                                    value_133 = value_132
                                                                value_134 = value_129.capacity
                                                                try:
                                                                    value_129.cells.append(_Cell(value_133))
                                                                    value_135 = len(value_129.cells)
                                                                    value_129.capacity = value_134 if value_135 <= value_134 else max(value_135, max(1, value_134 * 2))
                                                                    if value_129.capacity != value_134:
                                                                        value_129.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                value_121()
                                            else:
                                                def value_136():
                                                    nonlocal local_t2p_l23968_c66b1267b9_20, local_t2p_l23972_0f38d03a35_67, local_t2p_l23976_01b9759d73_78
                                                    with _roots.heap.statement_context:
                                                        value_137 = local_t2p_l23979_927b3d44dd_115.get()
                                                        _stmt_stack[-1].append(value_137)
                                                        if value_137 is None:
                                                            raise PortableFault(1, None)
                                                        value_138 = value_137.get()
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = local_t2p_l23978_21e76beac8_103.get()
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = _storage._copy_722c8d56560652(value_139, False)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = value_138.capacity
                                                        try:
                                                            value_138.cells.append(_Cell(value_140))
                                                            value_142 = len(value_138.cells)
                                                            value_138.capacity = value_141 if value_142 <= value_141 else max(value_142, max(1, value_141 * 2))
                                                            if value_138.capacity != value_141:
                                                                value_138.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_136()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_143 = local_t2p_l23976_01b9759d73_78
                                value_144 = value_143 + 1.0
                                local_t2p_l23976_01b9759d73_78 = value_144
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
                value_145 = local_t2p_l23975_509a75cd3f_77.get()
                _stmt_stack[-1].append(value_145)
                if value_145 is None:
                    raise PortableFault(1, None)
                value_146 = value_145.get()
                _stmt_stack[-1].append(value_146)
                value_147 = local_t2p_l23975_509a75cd3f_77.get()
                _stmt_stack[-1].append(value_147)
                if value_147 is None:
                    raise PortableFault(1, None)
                value_148 = value_147.get()
                _stmt_stack[-1].append(value_148)
                value_149 = len(value_148.cells)
                value_150 = int(value_149) & ((1 << 64) - 1)
                value_151 = float(value_150)
                value_152 = value_151 - 1.0
                value_153 = value_152
                if math.isnan(value_153):
                    value_153 = 0
                elif math.isinf(value_153):
                    value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                else:
                    value_153 = int(value_153)
                value_154 = int(value_153) & ((1 << 64) - 1)
                if value_154 < 0 or value_154 >= len(value_146.cells):
                    raise PortableFault(1, None)
                value_155 = value_146.cells[value_154].get()
                _stmt_stack[-1].append(value_155)
                if value_155 is None:
                    raise PortableFault(1, None)
                value_156 = value_155.get()
                _stmt_stack[-1].append(value_156)
                value_157 = len(value_156.cells)
                value_158 = int(value_157) & ((1 << 64) - 1)
                value_159 = float(value_158)
                value_160 = value_159 == 0.0
                if value_160:
                    _stmt_stack.append([])
                    try:
                        value_161 = local_t2p_l23975_509a75cd3f_77.get()
                        _stmt_stack[-1].append(value_161)
                        if value_161 is None:
                            raise PortableFault(1, None)
                        value_162 = value_161.get()
                        _stmt_stack[-1].append(value_162)
                        value_163 = len(value_162.cells)
                        value_164 = int(value_163) & ((1 << 64) - 1)
                        value_165 = value_164 > 0
                        if value_165:
                            _stmt_stack.append([])
                            try:
                                value_166 = local_t2p_l23975_509a75cd3f_77.get()
                                _stmt_stack[-1].append(value_166)
                                value_167 = local_t2p_l23975_509a75cd3f_77.get()
                                _stmt_stack[-1].append(value_167)
                                if value_167 is None:
                                    raise PortableFault(1, None)
                                value_168 = value_167.get()
                                _stmt_stack[-1].append(value_168)
                                value_169 = len(value_168.cells)
                                value_170 = int(value_169) & ((1 << 64) - 1)
                                value_171 = value_170 - 1
                                value_172 = int(value_171) & ((1 << 64) - 1)
                                if value_166 is None:
                                    raise PortableFault(1, None)
                                value_173 = value_166.get()
                                _stmt_stack[-1].append(value_173)
                                if value_172 < 0 or value_172 > len(value_173.cells):
                                    raise PortableFault(1, None)
                                for value_174 in value_173.cells[value_172:]:
                                    value_174.clear()
                                del value_173.cells[value_172:]
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_175 = local_t2p_l23975_509a75cd3f_77.get()
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a(state, value_176)
                        value_178 = value_177
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_178:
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
                        value_179 = _Vector([], 0)
                        local_t2p_l23981_0e9622e124_179 = _roots.bind(_Cell(value_179))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_181 = _roots.keep(local_t2p_l23981_0e9622e124_179)
                    value_182 = value_181
                local_t2p_l23982_930af5de2e_182 = value_182
                _roots.scopes[-1].append(local_t2p_l23982_930af5de2e_182)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l23983_a713e90a2f_183 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_185 = local_t2p_l23983_a713e90a2f_183
                            value_186 = local_t2p_l23975_509a75cd3f_77.get()
                            if value_186 is None:
                                raise PortableFault(1, None)
                            value_187 = value_186.get()
                            value_188 = len(value_187.cells)
                            value_189 = int(value_188) & ((1 << 64) - 1)
                            value_190 = float(value_189)
                            value_191 = value_185 < value_190
                            value_192 = value_191
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_192:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_193 = local_t2p_l23982_930af5de2e_182
                                if value_193 is None:
                                    raise PortableFault(1, None)
                                value_194 = value_193.get()
                                _stmt_stack[-1].append(value_194)
                                value_195 = local_t2p_l23975_509a75cd3f_77.get()
                                _stmt_stack[-1].append(value_195)
                                if value_195 is None:
                                    raise PortableFault(1, None)
                                value_196 = value_195.get()
                                _stmt_stack[-1].append(value_196)
                                value_197 = local_t2p_l23983_a713e90a2f_183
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
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476(state, value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = value_194.capacity
                                try:
                                    value_194.cells.append(_Cell(value_202))
                                    value_204 = len(value_194.cells)
                                    value_194.capacity = value_203 if value_204 <= value_203 else max(value_204, max(1, value_203 * 2))
                                    if value_194.capacity != value_203:
                                        value_194.owner = object()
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
                                value_205 = local_t2p_l23983_a713e90a2f_183
                                value_206 = value_205 + 1.0
                                local_t2p_l23983_a713e90a2f_183 = value_206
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
                value_207 = local_t2p_l23982_930af5de2e_182
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3(state, value_208)
                _stmt_stack[-1].append(value_209)
                local_t2p_l23984_fb7935d207_209 = value_209
                _roots.scopes[-1].append(local_t2p_l23984_fb7935d207_209)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_211 = _Vector([], 0)
                        local_t2p_l23985_cefbab48c3_211 = _roots.bind(_Cell(value_211))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_213 = _roots.keep(local_t2p_l23985_cefbab48c3_211)
                    value_214 = value_213
                local_t2p_l23986_2545c6c13d_214 = _roots.bind(_Cell(value_214))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l23987_388a4ed92e_215 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l23988_2c46d95747_216 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_218 = local_t2p_l23988_2c46d95747_216
                            value_219 = local_t2p_l23984_fb7935d207_209
                            if value_219 is None:
                                raise PortableFault(1, None)
                            value_220 = value_219.get()
                            value_221 = len(value_220.cells)
                            value_222 = int(value_221) & ((1 << 64) - 1)
                            value_223 = float(value_222)
                            value_224 = value_218 < value_223
                            value_225 = value_224
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_225:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_226 = local_t2p_l23984_fb7935d207_209
                                    if value_226 is None:
                                        raise PortableFault(1, None)
                                    value_227 = value_226.get()
                                    value_228 = local_t2p_l23988_2c46d95747_216
                                    value_229 = value_228
                                    if math.isnan(value_229):
                                        value_229 = 0
                                    elif math.isinf(value_229):
                                        value_229 = ((1 << 64) - 1) if value_229 > 0 else 0
                                    else:
                                        value_229 = int(value_229)
                                    value_230 = int(value_229) & ((1 << 64) - 1)
                                    if value_230 < 0 or value_230 >= len(value_227.cells):
                                        raise PortableFault(1, None)
                                    value_231 = value_227.cells[value_230].get()
                                    local_t2p_l23989_baef177e1e_231 = _roots.bind(_Cell(value_231))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_233 = local_t2p_l23988_2c46d95747_216
                                    value_234 = value_233 > 0.0
                                    value_235 = value_234
                                    if value_234:
                                        value_236 = local_t2p_l23989_baef177e1e_231.get()
                                        _stmt_stack[-1].append(value_236)
                                        if value_236 is None:
                                            raise PortableFault(1, None)
                                        value_237 = value_236.get()
                                        _stmt_stack[-1].append(value_237)
                                        value_238 = len(value_237.cells)
                                        value_239 = int(value_238) & ((1 << 64) - 1)
                                        value_240 = float(value_239)
                                        value_241 = value_240 > 0.0
                                        value_235 = value_241
                                    if value_235:
                                        def value_242():
                                            nonlocal local_t2p_l23968_c66b1267b9_20, local_t2p_l23972_0f38d03a35_67, local_t2p_l23987_388a4ed92e_215, local_t2p_l23988_2c46d95747_216
                                            with _roots.heap.statement_context:
                                                value_243 = local_t2p_l23987_388a4ed92e_215
                                                value_244 = local_t2p_l23967_552c12d511_12.get()
                                                _stmt_stack[-1].append(value_244)
                                                if value_244 is None:
                                                    raise PortableFault(1, None)
                                                value_245 = value_244.get()
                                                _stmt_stack[-1].append(value_245)
                                                value_246 = len(value_245.cells)
                                                value_247 = int(value_246) & ((1 << 64) - 1)
                                                value_248 = float(value_247)
                                                value_249 = value_243 < value_248
                                                if value_249:
                                                    with _roots.heap.statement_context:
                                                        value_250 = local_t2p_l23986_2545c6c13d_214.get()
                                                        _stmt_stack[-1].append(value_250)
                                                        if value_250 is None:
                                                            raise PortableFault(1, None)
                                                        value_251 = value_250.get()
                                                        _stmt_stack[-1].append(value_251)
                                                        value_252 = local_t2p_l23967_552c12d511_12.get()
                                                        _stmt_stack[-1].append(value_252)
                                                        if value_252 is None:
                                                            raise PortableFault(1, None)
                                                        value_253 = value_252.get()
                                                        _stmt_stack[-1].append(value_253)
                                                        value_254 = local_t2p_l23987_388a4ed92e_215
                                                        value_255 = value_254
                                                        if math.isnan(value_255):
                                                            value_255 = 0
                                                        elif math.isinf(value_255):
                                                            value_255 = ((1 << 64) - 1) if value_255 > 0 else 0
                                                        else:
                                                            value_255 = int(value_255)
                                                        value_256 = int(value_255) & ((1 << 64) - 1)
                                                        if value_256 < 0 or value_256 >= len(value_253.cells):
                                                            raise PortableFault(1, None)
                                                        value_257 = value_253.cells[value_256].get()
                                                        _stmt_stack[-1].append(value_257)
                                                        value_258 = _storage._copy_722c8d56560652(value_257, False)
                                                        _stmt_stack[-1].append(value_258)
                                                        value_259 = value_251.capacity
                                                        try:
                                                            value_251.cells.append(_Cell(value_258))
                                                            value_260 = len(value_251.cells)
                                                            value_251.capacity = value_259 if value_260 <= value_259 else max(value_260, max(1, value_259 * 2))
                                                            if value_251.capacity != value_259:
                                                                value_251.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                    try:
                                                        value_261 = local_t2p_l23987_388a4ed92e_215
                                                        value_262 = value_261 + 1.0
                                                        local_t2p_l23987_388a4ed92e_215 = value_262
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_263 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                            _stmt_stack[-1].append(value_263)
                                                            local_t2p_l23990_964d2a40c2_263 = value_263
                                                            _roots.scopes[-1].append(local_t2p_l23990_964d2a40c2_263)
                                                        with _roots.heap.statement_context:
                                                            value_265 = local_t2p_l23990_964d2a40c2_263
                                                            value_266 = _storage._copy_722c8d56560652(value_265, False)
                                                            _stmt_stack[-1].append(value_266)
                                                            value_267 = _Cell(value_266)
                                                            _stmt_stack[-1].append(value_267)
                                                            value_268 = _Cell("type")
                                                            _stmt_stack[-1].append(value_268)
                                                            value_269 = _Cell("separator")
                                                            _stmt_stack[-1].append(value_269)
                                                            value_270 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_269)
                                                            _stmt_stack[-1].append(value_270)
                                                            value_271 = _Cell(value_270)
                                                            _stmt_stack[-1].append(value_271)
                                                            value_272 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_267, value_268, value_271)
                                                        with _roots.heap.statement_context:
                                                            value_273 = local_t2p_l23986_2545c6c13d_214.get()
                                                            _stmt_stack[-1].append(value_273)
                                                            if value_273 is None:
                                                                raise PortableFault(1, None)
                                                            value_274 = value_273.get()
                                                            _stmt_stack[-1].append(value_274)
                                                            value_275 = local_t2p_l23990_964d2a40c2_263
                                                            value_276 = _storage._copy_722c8d56560652(value_275, False)
                                                            _stmt_stack[-1].append(value_276)
                                                            value_277 = value_274.capacity
                                                            try:
                                                                value_274.cells.append(_Cell(value_276))
                                                                value_278 = len(value_274.cells)
                                                                value_274.capacity = value_277 if value_278 <= value_277 else max(value_278, max(1, value_277 * 2))
                                                                if value_274.capacity != value_277:
                                                                    value_274.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                        value_242()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l23991_c629134556_278 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_280 = local_t2p_l23991_c629134556_278
                                                value_281 = local_t2p_l23989_baef177e1e_231.get()
                                                if value_281 is None:
                                                    raise PortableFault(1, None)
                                                value_282 = value_281.get()
                                                value_283 = len(value_282.cells)
                                                value_284 = int(value_283) & ((1 << 64) - 1)
                                                value_285 = float(value_284)
                                                value_286 = value_280 < value_285
                                                value_287 = value_286
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_287:
                                                break
                                            try:
                                                def value_288():
                                                    nonlocal local_t2p_l23968_c66b1267b9_20, local_t2p_l23972_0f38d03a35_67, local_t2p_l23987_388a4ed92e_215, local_t2p_l23988_2c46d95747_216, local_t2p_l23991_c629134556_278
                                                    with _roots.heap.statement_context:
                                                        value_289 = local_t2p_l23986_2545c6c13d_214.get()
                                                        _stmt_stack[-1].append(value_289)
                                                        if value_289 is None:
                                                            raise PortableFault(1, None)
                                                        value_290 = value_289.get()
                                                        _stmt_stack[-1].append(value_290)
                                                        value_291 = local_t2p_l23989_baef177e1e_231.get()
                                                        _stmt_stack[-1].append(value_291)
                                                        if value_291 is None:
                                                            raise PortableFault(1, None)
                                                        value_292 = value_291.get()
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = local_t2p_l23991_c629134556_278
                                                        value_294 = value_293
                                                        if math.isnan(value_294):
                                                            value_294 = 0
                                                        elif math.isinf(value_294):
                                                            value_294 = ((1 << 64) - 1) if value_294 > 0 else 0
                                                        else:
                                                            value_294 = int(value_294)
                                                        value_295 = int(value_294) & ((1 << 64) - 1)
                                                        if value_295 < 0 or value_295 >= len(value_292.cells):
                                                            raise PortableFault(1, None)
                                                        value_296 = value_292.cells[value_295].get()
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = _storage._copy_722c8d56560652(value_296, False)
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = value_290.capacity
                                                        try:
                                                            value_290.cells.append(_Cell(value_297))
                                                            value_299 = len(value_290.cells)
                                                            value_290.capacity = value_298 if value_299 <= value_298 else max(value_299, max(1, value_298 * 2))
                                                            if value_290.capacity != value_298:
                                                                value_290.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_288()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_300():
                                                    nonlocal local_t2p_l23968_c66b1267b9_20, local_t2p_l23972_0f38d03a35_67, local_t2p_l23987_388a4ed92e_215, local_t2p_l23988_2c46d95747_216, local_t2p_l23991_c629134556_278
                                                    try:
                                                        value_301 = local_t2p_l23991_c629134556_278
                                                        value_302 = value_301 + 1.0
                                                        local_t2p_l23991_c629134556_278 = value_302
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_300()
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
                                value_303 = local_t2p_l23988_2c46d95747_216
                                value_304 = value_303 + 1.0
                                local_t2p_l23988_2c46d95747_216 = value_304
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
                    local_t2p_l23992_7eab12db47_304 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_306 = local_t2p_l23992_7eab12db47_304
                            value_307 = local_t2p_l23986_2545c6c13d_214.get()
                            if value_307 is None:
                                raise PortableFault(1, None)
                            value_308 = value_307.get()
                            value_309 = len(value_308.cells)
                            value_310 = int(value_309) & ((1 << 64) - 1)
                            value_311 = float(value_310)
                            value_312 = value_306 < value_311
                            value_313 = value_312
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_313:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_314 = local_t2p_l23986_2545c6c13d_214.get()
                                    if value_314 is None:
                                        raise PortableFault(1, None)
                                    value_315 = value_314.get()
                                    value_316 = local_t2p_l23992_7eab12db47_304
                                    value_317 = value_316
                                    if math.isnan(value_317):
                                        value_317 = 0
                                    elif math.isinf(value_317):
                                        value_317 = ((1 << 64) - 1) if value_317 > 0 else 0
                                    else:
                                        value_317 = int(value_317)
                                    value_318 = int(value_317) & ((1 << 64) - 1)
                                    if value_318 < 0 or value_318 >= len(value_315.cells):
                                        raise PortableFault(1, None)
                                    value_319 = value_315.cells[value_318].get()
                                    value_320 = _storage._copy_722c8d56560652(value_319, False)
                                    local_t2p_l23993_99f95708d9_320 = _roots.bind(_Cell(value_320))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_322 = local_t2p_l23993_99f95708d9_320.get()
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = _storage._copy_722c8d56560652(value_322, False)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = _Cell(value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = _Cell("submenu")
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_324, value_325)
                                    _stmt_stack[-1].append(value_326)
                                    local_t2p_l23994_39aefe110d_326 = value_326
                                    _roots.scopes[-1].append(local_t2p_l23994_39aefe110d_326)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_328 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = _Cell(value_328)
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = _Cell("isArray")
                                    _stmt_stack[-1].append(value_330)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_331 = local_t2p_l23994_39aefe110d_326
                                            value_332 = _storage._copy_722c8d56560652(value_331, False)
                                            value_333 = _Cell(value_332)
                                            value_334 = _Vector([value_333], 1)
                                            local_t2p_l23995_c2d7743458_334 = _roots.bind(_Cell(value_334))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_336 = _roots.keep(local_t2p_l23995_c2d7743458_334)
                                        value_337 = value_336
                                    value_338 = _Cell(value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_329, value_330, value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = _Cell(value_339)
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_340)
                                    if value_341:
                                        def value_342():
                                            nonlocal local_t2p_l23968_c66b1267b9_20, local_t2p_l23972_0f38d03a35_67, local_t2p_l23987_388a4ed92e_215, local_t2p_l23992_7eab12db47_304
                                            with _roots.heap.statement_context:
                                                value_343 = local_t2p_l23993_99f95708d9_320.get()
                                                _stmt_stack[-1].append(value_343)
                                                value_344 = _storage._copy_722c8d56560652(value_343, False)
                                                _stmt_stack[-1].append(value_344)
                                                value_345 = _Cell(value_344)
                                                _stmt_stack[-1].append(value_345)
                                                value_346 = _Cell("submenu")
                                                _stmt_stack[-1].append(value_346)
                                                value_347 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_346)
                                                _stmt_stack[-1].append(value_347)
                                                value_348 = _Cell(value_347)
                                                _stmt_stack[-1].append(value_348)
                                                value_349 = local_t2p_l23964_1cca9b6652_0.get()
                                                _stmt_stack[-1].append(value_349)
                                                value_350 = _Cell(value_349)
                                                _stmt_stack[-1].append(value_350)
                                                value_351 = local_t2p_l23993_99f95708d9_320.get()
                                                _stmt_stack[-1].append(value_351)
                                                value_352 = _storage._copy_722c8d56560652(value_351, False)
                                                _stmt_stack[-1].append(value_352)
                                                value_353 = _Cell(value_352)
                                                _stmt_stack[-1].append(value_353)
                                                value_354 = _Cell("submenu")
                                                _stmt_stack[-1].append(value_354)
                                                value_355 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_353, value_354)
                                                _stmt_stack[-1].append(value_355)
                                                value_356 = _Cell(value_355)
                                                _stmt_stack[-1].append(value_356)
                                                value_357 = fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e(state, value_350, value_356)
                                                _stmt_stack[-1].append(value_357)
                                                value_358 = _Cell(value_357)
                                                _stmt_stack[-1].append(value_358)
                                                value_359 = _Cell(True)
                                                _stmt_stack[-1].append(value_359)
                                                value_360 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_345, value_348, value_358, value_359)
                                        value_342()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_361 = local_t2p_l23992_7eab12db47_304
                                value_362 = value_361 + 1.0
                                local_t2p_l23992_7eab12db47_304 = value_362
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
                value_363 = local_t2p_l23964_1cca9b6652_0.get()
                _stmt_stack[-1].append(value_363)
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = local_t2p_l23965_52c664a6a2_1.get()
                _stmt_stack[-1].append(value_365)
                value_366 = _storage._copy_722c8d56560652(value_365, False)
                _stmt_stack[-1].append(value_366)
                value_367 = _Cell(value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_364, value_367)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_369 = local_t2p_l23986_2545c6c13d_214.get()
                _stmt_stack[-1].append(value_369)
                value_370 = _Cell(value_369)
                _stmt_stack[-1].append(value_370)
                value_371 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_370)
                _stmt_stack[-1].append(value_371)
                _roots.operands[0].append(value_371)
                return value_371
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1(state, local_t2p_l23996_2c2e80b0a8_0, local_t2p_l23997_5d8659f506_1):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1"
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1 = True
    with state._heap.frame(state, (local_t2p_l23996_2c2e80b0a8_0, local_t2p_l23997_5d8659f506_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23996_2c2e80b0a8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l23997_5d8659f506_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_4, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l23997_5d8659f506_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l23998_5f5f3240d0_12 = value_12
                _roots.scopes[-1].append(local_t2p_l23998_5f5f3240d0_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = _Vector([], 0)
                        local_t2p_l23999_c9ad3d73b0_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l23999_c9ad3d73b0_14)
                    value_17 = value_16
                local_t2p_l24000_7648bc3e5f_17 = value_17
                _roots.scopes[-1].append(local_t2p_l24000_7648bc3e5f_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_19 = _Vector([], 0)
                        local_t2p_l24001_7f1dc3ecf1_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l24001_7f1dc3ecf1_19)
                    value_22 = value_21
                local_t2p_l24002_53b4d33dcb_22 = value_22
                _roots.scopes[-1].append(local_t2p_l24002_53b4d33dcb_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l24003_86b8d4ca83_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_25 = local_t2p_l24003_86b8d4ca83_23
                            value_26 = local_t2p_l23998_5f5f3240d0_12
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
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l23998_5f5f3240d0_12
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l24003_86b8d4ca83_23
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
                                value_39 = _storage._copy_722c8d56560652(value_38, False)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell("visible")
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = False
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_43, value_46)
                                value_48 = value_47
                                if not value_47:
                                    value_49 = local_t2p_l23998_5f5f3240d0_12
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l24003_86b8d4ca83_23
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
                                    value_55 = _storage._copy_722c8d56560652(value_54, False)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell("type")
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell("separator")
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_59, value_62)
                                    value_64 = not (value_63)
                                    value_48 = value_64
                                value_65 = value_48
                                if not value_48:
                                    value_66 = local_t2p_l24003_86b8d4ca83_23
                                    value_67 = value_66 == 0.0
                                    value_65 = value_67
                                value_68 = value_65
                                if not value_65:
                                    value_69 = local_t2p_l23998_5f5f3240d0_12
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = local_t2p_l24003_86b8d4ca83_23
                                    value_72 = value_71 - 1.0
                                    value_73 = value_72
                                    if math.isnan(value_73):
                                        value_73 = 0
                                    elif math.isinf(value_73):
                                        value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                    else:
                                        value_73 = int(value_73)
                                    value_74 = int(value_73) & ((1 << 64) - 1)
                                    if value_74 < 0 or value_74 >= len(value_70.cells):
                                        raise PortableFault(1, None)
                                    value_75 = value_70.cells[value_74].get()
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _storage._copy_722c8d56560652(value_75, False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("type")
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("separator")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_80, value_83)
                                    value_85 = not (value_84)
                                    value_68 = value_85
                                if value_68:
                                    with _roots.heap.statement_context:
                                        value_86 = local_t2p_l24000_7648bc3e5f_17
                                        if value_86 is None:
                                            raise PortableFault(1, None)
                                        value_87 = value_86.get()
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = local_t2p_l23998_5f5f3240d0_12
                                        if value_88 is None:
                                            raise PortableFault(1, None)
                                        value_89 = value_88.get()
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = local_t2p_l24003_86b8d4ca83_23
                                        value_91 = value_90
                                        if math.isnan(value_91):
                                            value_91 = 0
                                        elif math.isinf(value_91):
                                            value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                        else:
                                            value_91 = int(value_91)
                                        value_92 = int(value_91) & ((1 << 64) - 1)
                                        if value_92 < 0 or value_92 >= len(value_89.cells):
                                            raise PortableFault(1, None)
                                        value_93 = value_89.cells[value_92].get()
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _storage._copy_722c8d56560652(value_93, False)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = value_87.capacity
                                        try:
                                            value_87.cells.append(_Cell(value_94))
                                            value_96 = len(value_87.cells)
                                            value_87.capacity = value_95 if value_96 <= value_95 else max(value_96, max(1, value_95 * 2))
                                            if value_87.capacity != value_95:
                                                value_87.owner = object()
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
                                value_97 = local_t2p_l24003_86b8d4ca83_23
                                value_98 = value_97 + 1.0
                                local_t2p_l24003_86b8d4ca83_23 = value_98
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
                    local_t2p_l24004_29b9f8146c_98 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_100 = local_t2p_l24004_29b9f8146c_98
                            value_101 = local_t2p_l24000_7648bc3e5f_17
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101.get()
                            value_103 = len(value_102.cells)
                            value_104 = int(value_103) & ((1 << 64) - 1)
                            value_105 = float(value_104)
                            value_106 = value_100 < value_105
                            value_107 = value_106
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_107:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_108 = local_t2p_l24000_7648bc3e5f_17
                                if value_108 is None:
                                    raise PortableFault(1, None)
                                value_109 = value_108.get()
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l24004_29b9f8146c_98
                                value_111 = value_110
                                if math.isnan(value_111):
                                    value_111 = 0
                                elif math.isinf(value_111):
                                    value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                                else:
                                    value_111 = int(value_111)
                                value_112 = int(value_111) & ((1 << 64) - 1)
                                if value_112 < 0 or value_112 >= len(value_109.cells):
                                    raise PortableFault(1, None)
                                value_113 = value_109.cells[value_112].get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = _storage._copy_722c8d56560652(value_113, False)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell("visible")
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_115, value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = False
                                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_119,))
                                _stmt_stack[-1].append(value_120)
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_118, value_121)
                                value_123 = value_122
                                if not value_122:
                                    value_124 = local_t2p_l24000_7648bc3e5f_17
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = local_t2p_l24004_29b9f8146c_98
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
                                    value_130 = _storage._copy_722c8d56560652(value_129, False)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell("type")
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_131, value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell("separator")
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_134, value_137)
                                    value_139 = not (value_138)
                                    value_123 = value_139
                                value_140 = value_123
                                if not value_123:
                                    value_141 = local_t2p_l24004_29b9f8146c_98
                                    value_142 = value_141 != 0.0
                                    value_143 = value_142
                                    if value_142:
                                        value_144 = local_t2p_l24004_29b9f8146c_98
                                        value_145 = local_t2p_l24000_7648bc3e5f_17
                                        if value_145 is None:
                                            raise PortableFault(1, None)
                                        value_146 = value_145.get()
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = len(value_146.cells)
                                        value_148 = int(value_147) & ((1 << 64) - 1)
                                        value_149 = float(value_148)
                                        value_150 = value_149 - 1.0
                                        value_151 = value_144 != value_150
                                        value_143 = value_151
                                    value_140 = value_143
                                if value_140:
                                    with _roots.heap.statement_context:
                                        value_152 = local_t2p_l24002_53b4d33dcb_22
                                        if value_152 is None:
                                            raise PortableFault(1, None)
                                        value_153 = value_152.get()
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = local_t2p_l24000_7648bc3e5f_17
                                        if value_154 is None:
                                            raise PortableFault(1, None)
                                        value_155 = value_154.get()
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = local_t2p_l24004_29b9f8146c_98
                                        value_157 = value_156
                                        if math.isnan(value_157):
                                            value_157 = 0
                                        elif math.isinf(value_157):
                                            value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
                                        else:
                                            value_157 = int(value_157)
                                        value_158 = int(value_157) & ((1 << 64) - 1)
                                        if value_158 < 0 or value_158 >= len(value_155.cells):
                                            raise PortableFault(1, None)
                                        value_159 = value_155.cells[value_158].get()
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = _storage._copy_722c8d56560652(value_159, False)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = value_153.capacity
                                        try:
                                            value_153.cells.append(_Cell(value_160))
                                            value_162 = len(value_153.cells)
                                            value_153.capacity = value_161 if value_162 <= value_161 else max(value_162, max(1, value_161 * 2))
                                            if value_153.capacity != value_161:
                                                value_153.owner = object()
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
                                value_163 = local_t2p_l24004_29b9f8146c_98
                                value_164 = value_163 + 1.0
                                local_t2p_l24004_29b9f8146c_98 = value_164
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
                value_165 = local_t2p_l23996_2c2e80b0a8_0.get()
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = local_t2p_l23997_5d8659f506_1.get()
                _stmt_stack[-1].append(value_167)
                value_168 = _storage._copy_722c8d56560652(value_167, False)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_166, value_169)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_171 = local_t2p_l24002_53b4d33dcb_22
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_172)
                _stmt_stack[-1].append(value_173)
                _roots.operands[0].append(value_173)
                return value_173
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe(state, local_t2p_l24005_161b784b0e_0, local_t2p_l24006_1c3138c4a4_1) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe"
    with state._heap.frame(state, (local_t2p_l24005_161b784b0e_0, local_t2p_l24006_1c3138c4a4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24005_161b784b0e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l24006_1c3138c4a4_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_6 = value_3.invoke(value_5)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2(state, local_t2p_l24007_c171b75103_0, local_t2p_l24008_0f469c6190_1, local_t2p_l24009_7617e4bfd1_2, local_t2p_l24010_66ad3e38cb_3) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2"
    with state._heap.frame(state, (local_t2p_l24007_c171b75103_0, local_t2p_l24008_0f469c6190_1, local_t2p_l24009_7617e4bfd1_2, local_t2p_l24010_66ad3e38cb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = -(1.0)
                local_t2p_l24011_3885a84cda_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l24012_0e5091d528_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l24012_0e5091d528_6
                            value_9 = local_t2p_l24007_c171b75103_0.get()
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
                                value_16 = local_t2p_l24007_c171b75103_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l24012_0e5091d528_6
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
                                value_22 = _storage._copy_722c8d56560652(value_21, False)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l24010_66ad3e38cb_3.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _storage._copy_722c8d56560652(value_24, False)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb(state, value_23, value_26)
                                if value_27:
                                    try:
                                        value_28 = local_t2p_l24012_0e5091d528_6
                                        local_t2p_l24011_3885a84cda_5 = value_28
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
                                value_29 = local_t2p_l24012_0e5091d528_6
                                value_30 = value_29 + 1.0
                                local_t2p_l24012_0e5091d528_6 = value_30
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
                value_31 = local_t2p_l24011_3885a84cda_5
                value_32 = value_31 >= 0.0
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l24008_0f469c6190_1.get()
                        _stmt_stack[-1].append(value_33)
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l24011_3885a84cda_5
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
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l24009_7617e4bfd1_2.get()
                        value_41 = value_39.capacity
                        try:
                            value_39.cells.append(_Cell(value_40))
                            value_42 = len(value_39.cells)
                            value_39.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                            if value_39.capacity != value_41:
                                value_39.owner = object()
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

def fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470(state, local_t2p_l24013_5e419de1c2_0, local_t2p_l24014_5e0fd68220_1, local_t2p_l24015_a200147a68_2, local_t2p_l24016_2b3765de3f_3) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470"
    with state._heap.frame(state, (local_t2p_l24013_5e419de1c2_0, local_t2p_l24014_5e0fd68220_1, local_t2p_l24015_a200147a68_2, local_t2p_l24016_2b3765de3f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = -(1.0)
                local_t2p_l24017_78de703410_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l24018_eefb316636_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l24018_eefb316636_6
                            value_9 = local_t2p_l24013_5e419de1c2_0.get()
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
                                value_16 = local_t2p_l24013_5e419de1c2_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l24018_eefb316636_6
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
                                value_22 = _storage._copy_722c8d56560652(value_21, False)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l24016_2b3765de3f_3.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _storage._copy_722c8d56560652(value_24, False)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb(state, value_23, value_26)
                                if value_27:
                                    try:
                                        value_28 = local_t2p_l24018_eefb316636_6
                                        local_t2p_l24017_78de703410_5 = value_28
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
                                value_29 = local_t2p_l24018_eefb316636_6
                                value_30 = value_29 + 1.0
                                local_t2p_l24018_eefb316636_6 = value_30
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
                value_31 = local_t2p_l24017_78de703410_5
                value_32 = value_31 >= 0.0
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l24014_5e0fd68220_1.get()
                        _stmt_stack[-1].append(value_33)
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l24015_a200147a68_2.get()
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
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l24017_78de703410_5
                        value_41 = value_39.capacity
                        try:
                            value_39.cells.append(_Cell(value_40))
                            value_42 = len(value_39.cells)
                            value_39.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                            if value_39.capacity != value_41:
                                value_39.owner = object()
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

def fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f(state, local_t2p_l24019_4115259d87_0, local_t2p_l24020_3099054680_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f"
    with state._heap.frame(state, (local_t2p_l24019_4115259d87_0, local_t2p_l24020_3099054680_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24019_4115259d87_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24020_3099054680_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = value_4.capacity
                try:
                    value_4.cells.append(_Cell(value_6))
                    value_8 = len(value_4.cells)
                    value_4.capacity = value_7 if value_8 <= value_7 else max(value_8, max(1, value_7 * 2))
                    if value_4.capacity != value_7:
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

def fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9(state, local_t2p_l24021_686616aa11_0, local_t2p_l24022_613b64963b_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9"
    with state._heap.frame(state, (local_t2p_l24021_686616aa11_0, local_t2p_l24022_613b64963b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24021_686616aa11_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24022_613b64963b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = value_4.capacity
                try:
                    value_4.cells.append(_Cell(value_6))
                    value_8 = len(value_4.cells)
                    value_4.capacity = value_7 if value_8 <= value_7 else max(value_8, max(1, value_7 * 2))
                    if value_4.capacity != value_7:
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

def fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868(state, local_t2p_l24023_38fd707a85_0, local_t2p_l24024_031dc37773_1, local_t2p_l24025_a65bf40365_2, local_t2p_l24026_b3d4b87f43_3) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868"
    with state._heap.frame(state, (local_t2p_l24023_38fd707a85_0, local_t2p_l24024_031dc37773_1, local_t2p_l24025_a65bf40365_2, local_t2p_l24026_b3d4b87f43_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24023_38fd707a85_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24026_b3d4b87f43_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24025_a65bf40365_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da(state, value_6, value_9, value_11)
                local_t2p_l24027_53f3e98894_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l24027_53f3e98894_12
                value_15 = value_14 >= 0.0
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l24024_031dc37773_1.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l24027_53f3e98894_12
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
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l24025_a65bf40365_2.get()
                        value_24 = value_22.capacity
                        try:
                            value_22.cells.append(_Cell(value_23))
                            value_25 = len(value_22.cells)
                            value_22.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                            if value_22.capacity != value_24:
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

def fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb(state, local_t2p_l24028_8b2486eeb2_0, local_t2p_l24029_37465f2c4d_1, local_t2p_l24030_0ea144fce8_2, local_t2p_l24031_3cea899349_3) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb"
    with state._heap.frame(state, (local_t2p_l24028_8b2486eeb2_0, local_t2p_l24029_37465f2c4d_1, local_t2p_l24030_0ea144fce8_2, local_t2p_l24031_3cea899349_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24028_8b2486eeb2_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24031_3cea899349_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24030_0ea144fce8_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da(state, value_6, value_9, value_11)
                local_t2p_l24032_2fd4e8f603_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l24032_2fd4e8f603_12
                value_15 = value_14 >= 0.0
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l24029_37465f2c4d_1.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l24030_0ea144fce8_2.get()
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
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l24032_2fd4e8f603_12
                        value_24 = value_22.capacity
                        try:
                            value_22.cells.append(_Cell(value_23))
                            value_25 = len(value_22.cells)
                            value_22.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                            if value_22.capacity != value_24:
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
                        local_t2p_l71921_f466d18ff4_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l71921_f466d18ff4_2)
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

def fn_t2p_rt_electron_menu_order_ts_t2p_u74327_a88828014d(state):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_u74327_a88828014d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_menu_order_ts_methods_43_1d05240bdf(state)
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
