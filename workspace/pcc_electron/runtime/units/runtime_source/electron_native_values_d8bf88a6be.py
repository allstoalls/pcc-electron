# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_native_values_ts_JsElect_70c04487e2(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6e61746976655f76616c7565735f7473_s4a73456c656374726f6e4576656e745265616c6d5f353030"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_emitter_886f7a3925(self):
        return self._cell(0)

    @property
    def _slot_nativePrototype_e909247de8(self):
        return self._cell(1)

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1_135d58562b_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_6, value_10, value_14, value_18, value_19, value_21)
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

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8, unit_ac73ed8aef22, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8 = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_c1a906dfc78e.fn_t2p_rt_electron_image_tray_metadata_ts_j_e68fa6f4a1(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l4_683efe3e44_3 = value_3
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l5_b0cb50bf84_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l5_b0cb50bf84_4
                            value_7 = local_t2p_l4_683efe3e44_3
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
                            with _roots.heap.scope_context:
                                try:
                                    value_14 = local_t2p_l4_683efe3e44_3
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = local_t2p_l5_b0cb50bf84_4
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
                                    local_t2p_l6_67104717c4_19 = _roots.bind(_Cell(value_19))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l6_67104717c4_19.get()
                                    _stmt_stack[-1].append(value_21)
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                    value_24 = local_t2p_l2_2f5406a576_0.get()
                                    value_25 = value_23 == value_24
                                    if value_25:
                                        def value_26():
                                            nonlocal local_t2p_l5_b0cb50bf84_4
                                            with _roots.heap.statement_context:
                                                value_27 = local_t2p_l6_67104717c4_19.get()
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = _Cell(value_27)
                                                _stmt_stack[-1].append(value_28)
                                                value_29 = local_t2p_l3_4724bf89c3_1.get()
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = _Cell(value_29)
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, value_28, value_30)
                                                _stmt_stack[-1].append(value_31)
                                                _roots.operands[0].append(value_31)
                                                return (value_31,)
                                        _forwarded = value_26()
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
                                value_32 = local_t2p_l5_b0cb50bf84_4
                                value_33 = value_32 + 1.0
                                local_t2p_l5_b0cb50bf84_4 = value_33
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
                value_34 = local_t2p_l2_2f5406a576_0.get()
                value_35 = "t2p: native desktop callable metadata is absent: " + value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_36)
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

def fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b"
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7_cf2c831fd4_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l8_73d7c64049_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = value_8.clone() if value_8 is not None else None
                        value_10 = _Cell(value_9)
                        return value_7(value_10)
                    return _Function(fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282, invoke, clone, state._function_code(fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282), (state, capture0,))
                value_11 = _roots.keep(value_7(value_6))
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8(state, value_4, value_12)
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

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, local_t2p_l13_7c5e0b83ce_4, local_t2p_l14_1e0578a88a_5) -> None:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2 = True
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, local_t2p_l13_7c5e0b83ce_4, local_t2p_l14_1e0578a88a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l9_48b1474cb7_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10.tag != 7:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l10_bfb1783f2d_1.get()
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l11_3de17e38ad_2.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l12_ce5cecb714_3.get()
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l13_7c5e0b83ce_4.get()
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l14_1e0578a88a_5.get()
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_12, value_14, value_16, value_18, value_20, value_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = _Cell("t2p: native desktop data owner is not an object")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_24)
                        _stmt_stack[-1].append(value_25)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, local_t2p_l19_4c1a73dcb3_4, local_t2p_l20_414de710bd_5) -> None:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79 = True
    with state._heap.frame(state, (local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, local_t2p_l19_4c1a73dcb3_4, local_t2p_l20_414de710bd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l15_c11a0aeb31_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: native accessor owner is not an object")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_10)
                        _stmt_stack[-1].append(value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l15_c11a0aeb31_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12.tag != 7:
                    raise PortableFault(1, None)
                value_13 = value_12._read(0)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l16_0ee134e0ea_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l17_abcbcd630c_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l18_8601e4b9fd_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l19_4c1a73dcb3_4.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_14, value_16, value_18, value_20, value_22)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l21_5df930dc86_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l21_5df930dc86_23
                            value_26 = local_t2p_l15_c11a0aeb31_0.get()
                            if value_26.tag != 7:
                                raise PortableFault(1, None)
                            value_27 = value_26._read(0)
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = len(value_30.cells)
                            value_32 = int(value_31) & ((1 << 64) - 1)
                            value_33 = float(value_32)
                            value_34 = value_25 < value_33
                            value_35 = value_34
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_35:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_36 = local_t2p_l15_c11a0aeb31_0.get()
                                    if value_36.tag != 7:
                                        raise PortableFault(1, None)
                                    value_37 = value_36._read(0)
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    value_41 = local_t2p_l21_5df930dc86_23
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
                                    local_t2p_l22_ac72df1520_44 = _roots.bind(_Cell(value_44))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_46 = local_t2p_l22_ac72df1520_44.get()
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                                    local_t2p_l23_70c7383ef8_48 = value_48
                                    _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_48)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_50 = local_t2p_l23_70c7383ef8_48
                                    value_51 = value_50.tag
                                    value_52 = value_51 == 4
                                    value_53 = value_52
                                    if value_52:
                                        value_54 = local_t2p_l23_70c7383ef8_48
                                        if value_54.tag != 4:
                                            raise PortableFault(1, None)
                                        value_55 = value_54._read(0)
                                        value_56 = local_t2p_l16_0ee134e0ea_1.get()
                                        value_57 = value_55 == value_56
                                        value_53 = value_57
                                    if value_53:
                                        def value_58():
                                            nonlocal local_t2p_l21_5df930dc86_23
                                            try:
                                                value_59 = None
                                                try:
                                                    value_61 = local_t2p_l22_ac72df1520_44.get()
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    value_60 = value_62
                                                except PortableFault as value_63:
                                                    value_59 = value_63
                                                    value_60 = None
                                                value_64 = local_t2p_l20_414de710bd_5.get()
                                                if value_59 is not None:
                                                    raise value_59
                                                value_60._cell(7).value = value_64
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_58()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_65 = local_t2p_l21_5df930dc86_23
                                value_66 = value_65 + 1.0
                                local_t2p_l21_5df930dc86_23 = value_66
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2) -> None:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272 = True
    with state._heap.frame(state, (local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_c1a906dfc78e.fn_t2p_rt_electron_image_tray_metadata_ts_j_a9af105135(state)
                _stmt_stack[-1].append(value_4)
                local_t2p_l27_bbe1d21ecf_4 = value_4
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_4)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l28_fa5f01525c_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = local_t2p_l28_fa5f01525c_5
                            value_8 = local_t2p_l27_bbe1d21ecf_4
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_7 < value_12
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
                                    value_15 = local_t2p_l27_bbe1d21ecf_4
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = local_t2p_l28_fa5f01525c_5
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
                                    local_t2p_l29_4c5d1997b2_20 = _roots.bind(_Cell(value_20))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_22 = local_t2p_l29_4c5d1997b2_20.get()
                                    _stmt_stack[-1].append(value_22)
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                                    value_25 = local_t2p_l25_e68f9c066f_1.get()
                                    value_26 = value_24 == value_25
                                    if value_26:
                                        def value_27():
                                            nonlocal local_t2p_l28_fa5f01525c_5
                                            with _roots.heap.statement_context:
                                                value_28 = local_t2p_l29_4c5d1997b2_20.get()
                                                _stmt_stack[-1].append(value_28)
                                                if value_28 is None:
                                                    raise PortableFault(1, None)
                                                value_29 = value_28.get()
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = (value_29._fields[5].get() if value_29._addressed & (1 << 5) else value_29._fields[5])
                                                if value_30:
                                                    with _roots.heap.statement_context:
                                                        value_31 = local_t2p_l24_80c640f929_0.get()
                                                        _stmt_stack[-1].append(value_31)
                                                        value_32 = _Cell(value_31)
                                                        _stmt_stack[-1].append(value_32)
                                                        value_33 = local_t2p_l29_4c5d1997b2_20.get()
                                                        _stmt_stack[-1].append(value_33)
                                                        if value_33 is None:
                                                            raise PortableFault(1, None)
                                                        value_34 = value_33.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                                        value_36 = _Cell(value_35)
                                                        _stmt_stack[-1].append(value_36)
                                                        value_37 = local_t2p_l26_3953cfda15_2.get()
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = local_t2p_l29_4c5d1997b2_20.get()
                                                        _stmt_stack[-1].append(value_38)
                                                        if value_38 is None:
                                                            raise PortableFault(1, None)
                                                        value_39 = value_38.get()
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                                                        value_41 = value_40 + ".get"
                                                        if value_37 is None:
                                                            raise PortableFault(1, None)
                                                        value_42 = value_37.invoke(value_41)
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = local_t2p_l26_3953cfda15_2.get()
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = local_t2p_l29_4c5d1997b2_20.get()
                                                        _stmt_stack[-1].append(value_45)
                                                        if value_45 is None:
                                                            raise PortableFault(1, None)
                                                        value_46 = value_45.get()
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                                                        value_48 = value_47 + ".set"
                                                        if value_44 is None:
                                                            raise PortableFault(1, None)
                                                        value_49 = value_44.invoke(value_48)
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = _Cell(value_49)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = local_t2p_l29_4c5d1997b2_20.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        if value_51 is None:
                                                            raise PortableFault(1, None)
                                                        value_52 = value_51.get()
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
                                                        value_54 = _Cell(value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = local_t2p_l29_4c5d1997b2_20.get()
                                                        _stmt_stack[-1].append(value_55)
                                                        if value_55 is None:
                                                            raise PortableFault(1, None)
                                                        value_56 = value_55.get()
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                                                        value_58 = _Cell(value_57)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_32, value_36, value_43, value_50, value_54, value_58)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_60 = local_t2p_l24_80c640f929_0.get()
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = _Cell(value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = local_t2p_l29_4c5d1997b2_20.get()
                                                        _stmt_stack[-1].append(value_62)
                                                        if value_62 is None:
                                                            raise PortableFault(1, None)
                                                        value_63 = value_62.get()
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = local_t2p_l26_3953cfda15_2.get()
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = local_t2p_l29_4c5d1997b2_20.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        if value_67 is None:
                                                            raise PortableFault(1, None)
                                                        value_68 = value_67.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
                                                        if value_66 is None:
                                                            raise PortableFault(1, None)
                                                        value_70 = value_66.invoke(value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = _Cell(value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = local_t2p_l29_4c5d1997b2_20.get()
                                                        _stmt_stack[-1].append(value_72)
                                                        if value_72 is None:
                                                            raise PortableFault(1, None)
                                                        value_73 = value_72.get()
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = (value_73._fields[2].get() if value_73._addressed & (1 << 2) else value_73._fields[2])
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = local_t2p_l29_4c5d1997b2_20.get()
                                                        _stmt_stack[-1].append(value_76)
                                                        if value_76 is None:
                                                            raise PortableFault(1, None)
                                                        value_77 = value_76.get()
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = (value_77._fields[4].get() if value_77._addressed & (1 << 4) else value_77._fields[4])
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = local_t2p_l29_4c5d1997b2_20.get()
                                                        _stmt_stack[-1].append(value_80)
                                                        if value_80 is None:
                                                            raise PortableFault(1, None)
                                                        value_81 = value_80.get()
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = (value_81._fields[3].get() if value_81._addressed & (1 << 3) else value_81._fields[3])
                                                        value_83 = _Cell(value_82)
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_61, value_65, value_71, value_75, value_79, value_83)
                                        value_27()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_85 = local_t2p_l28_fa5f01525c_5
                                value_86 = value_85 + 1.0
                                local_t2p_l28_fa5f01525c_5 = value_86
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc, unit_232313f05355
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc = True
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l31_c45a39a612_1.get()
                value_4 = local_t2p_l30_f4b3324412_0.get()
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
                        value_10 = _Cell("Insufficient number of arguments.")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_10)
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
            try:
                value_12 = local_t2p_l30_f4b3324412_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = local_t2p_l31_c45a39a612_1.get()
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
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1) -> str:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97, unit_232313f05355
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97 = True
    with state._heap.frame(state, (local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l32_adacdc6612_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 4
                if value_5:
                    try:
                        value_6 = local_t2p_l32_adacdc6612_0.get()
                        if value_6.tag != 4:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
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
                value_8 = local_t2p_l33_2273933e52_1.get()
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l32_adacdc6612_0.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = value_10.tag
                    value_12 = value_11 == 1
                    value_9 = value_12
                if value_9:
                    try:
                        return ""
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
                value_13 = local_t2p_l32_adacdc6612_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = value_13.tag
                value_15 = value_14 == 0
                if value_15:
                    value_16 = "undefined"
                else:
                    value_17 = local_t2p_l32_adacdc6612_0.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = value_17.tag
                    value_19 = value_18 == 1
                    if value_19:
                        value_20 = "null"
                    else:
                        value_20 = ""
                    value_16 = value_20
                local_t2p_l34_ff37ecc8ca_20 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l34_ff37ecc8ca_20
                value_23 = "Error processing argument at index 0, conversion failure from " + value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_24)
                _stmt_stack[-1].append(value_25)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf = False
def fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf(state):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf, unit_232313f05355, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fb242695fc4b
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_c as unit_fb242695fc4b
        _linked_fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fb242695fc4b.fn_t2p_rt_node24_events_ts_jsNode24Emitter__66e5d05eee(state)
                _stmt_stack[-1].append(value_1)
                local_t2p_l35_b2aa569bbd_1 = value_1
                _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_1)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l35_b2aa569bbd_1
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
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
                local_t2p_l36_817f2a98e4_11 = value_11
                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("NativeEventEmitter.prototype.constructor")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_14()
                    return _Function(fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb, invoke, clone, state._function_code(fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l37_91a9f6584d_17 = value_17
                _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l36_817f2a98e4_11
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("constructor")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l37_91a9f6584d_17
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_20, value_21, value_23, value_24, value_25, value_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l37_91a9f6584d_17
                value_29 = value_28.tag
                value_30 = value_29 == 7
                if value_30:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l38_1ba6fabe56_30 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_32 = local_t2p_l38_1ba6fabe56_30
                                    value_33 = local_t2p_l37_91a9f6584d_17
                                    if value_33.tag != 7:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_37 = value_36.get()
                                    value_38 = len(value_37.cells)
                                    value_39 = int(value_38) & ((1 << 64) - 1)
                                    value_40 = float(value_39)
                                    value_41 = value_32 < value_40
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
                                            value_43 = local_t2p_l37_91a9f6584d_17
                                            if value_43.tag != 7:
                                                raise PortableFault(1, None)
                                            value_44 = value_43._read(0)
                                            if value_44 is None:
                                                raise PortableFault(1, None)
                                            value_45 = value_44.get()
                                            value_46 = (value_45._fields[3].get() if value_45._addressed & (1 << 3) else value_45._fields[3])
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            value_48 = local_t2p_l38_1ba6fabe56_30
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
                                            local_t2p_l39_f5e4bdac94_51 = _roots.bind(_Cell(value_51))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_53 = local_t2p_l39_f5e4bdac94_51.get()
                                            if value_53 is None:
                                                raise PortableFault(1, None)
                                            value_54 = value_53.get()
                                            value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                                            local_t2p_l40_8779ef86a9_55 = value_55
                                            _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_55)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_57 = local_t2p_l40_8779ef86a9_55
                                            value_58 = value_57.tag
                                            value_59 = value_58 == 4
                                            value_60 = value_59
                                            if value_59:
                                                value_61 = local_t2p_l40_8779ef86a9_55
                                                if value_61.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_62 = value_61._read(0)
                                                value_63 = value_62 == "prototype"
                                                value_60 = value_63
                                            if value_60:
                                                def value_64():
                                                    nonlocal local_t2p_l38_1ba6fabe56_30
                                                    try:
                                                        value_65 = None
                                                        try:
                                                            value_67 = local_t2p_l39_f5e4bdac94_51.get()
                                                            if value_67 is None:
                                                                raise PortableFault(1, None)
                                                            value_68 = value_67.get()
                                                            value_66 = value_68
                                                        except PortableFault as value_69:
                                                            value_65 = value_69
                                                            value_66 = None
                                                        if value_65 is not None:
                                                            raise value_65
                                                        value_66._cell(8).value = "native EventEmitter constructor prototype needs its native template protocol"
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_64()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_70 = local_t2p_l38_1ba6fabe56_30
                                        value_71 = value_70 + 1.0
                                        local_t2p_l38_1ba6fabe56_30 = value_71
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
                    try:
                        value_72 = local_t2p_l35_b2aa569bbd_1
                        value_73 = local_t2p_l36_817f2a98e4_11
                        value_74 = Type_t2p_rt_electron_native_values_ts_JsElect_70c04487e2(value_72, value_73)
                        local_t2p_l41_2e65edf862_74 = _roots.bind(_Cell(value_74))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_76 = _roots.keep(local_t2p_l41_2e65edf862_74)
                    value_77 = value_76
                _roots.operands[0].append(value_77)
                return value_77
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95 = True
    with state._heap.frame(state, (local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l42_cf6373f4d7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l42_cf6373f4d7_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
                    try:
                        value_10 = local_t2p_l43_afdf41e8b9_1.get()
                        _roots.operands[0].append(value_10)
                        return value_10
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
                value_11 = local_t2p_l42_cf6373f4d7_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 == 7
                if value_13:
                    try:
                        value_14 = local_t2p_l42_cf6373f4d7_0.get()
                        _roots.operands[0].append(value_14)
                        return value_14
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
                value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005(state)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l42_cf6373f4d7_0.get()
                        value_20 = _Cell(value_19)
                        value_21 = _Vector([value_20], 1)
                        local_t2p_l44_98e87f3811_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l44_98e87f3811_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_16, value_18, value_25)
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

def fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4):
    "Generated function: fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282"
    with state._heap.frame(state, (local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l45_43479e4ff3_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l48_6e13c3f6c3_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l49_dfa465f779_4.get()
                _stmt_stack[-1].append(value_8)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_7, value_8)
                _stmt_stack[-1].append(value_9)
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

_linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb = False
def fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb"
    global _linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb = True
    with state._heap.frame(state, (local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: native EventEmitter constructor allocation needs its native template protocol")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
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
