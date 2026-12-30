# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_event_ts_JsElectronEvent_cec179171b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566363537363635366537343566373437335f7334613733343536633635363337343732366636653435373636353665373437333566333733383333"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(0)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(1)

    @property
    def _slot_states_923b4b90ea(self):
        return self._cell(2)

_linked_fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5 = False
def fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, local_t2p_l22350_0409c2ff03_0, local_t2p_l22351_d0c8977ecf_1):
    "Generated function: fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5"
    global _linked_fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5, unit_4c5cef84dd7f, unit_6ec0dbd18efc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5:
        from pcc_electron.runtime.units.runtime_source import electron_theme_metadata_a357ab6fc9 as unit_4c5cef84dd7f
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5 = True
    with state._heap.frame(state, (local_t2p_l22350_0409c2ff03_0, local_t2p_l22351_d0c8977ecf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_4c5cef84dd7f.fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l22352_cf4d24e056_3 = value_3
                _roots.scopes[-1].append(local_t2p_l22352_cf4d24e056_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l22353_a264cf3bb7_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l22353_a264cf3bb7_4
                            value_7 = local_t2p_l22352_cf4d24e056_3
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
                                value_14 = local_t2p_l22352_cf4d24e056_3
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l22353_a264cf3bb7_4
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
                                value_22 = local_t2p_l22350_0409c2ff03_0.get()
                                value_23 = value_21 == value_22
                                if value_23:
                                    with _roots.heap.statement_context:
                                        value_24 = local_t2p_l22352_cf4d24e056_3
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = local_t2p_l22353_a264cf3bb7_4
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
                                        value_31 = local_t2p_l22351_d0c8977ecf_1.get()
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
                                value_34 = local_t2p_l22353_a264cf3bb7_4
                                value_35 = value_34 + 1.0
                                local_t2p_l22353_a264cf3bb7_4 = value_35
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
                value_36 = local_t2p_l22350_0409c2ff03_0.get()
                value_37 = "t2p: native theme/Event metadata is absent: " + value_36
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

_linked_fn_t2p_rt_electron_event_ts_state_1217____77a41ff583 = False
def fn_t2p_rt_electron_event_ts_state_1217____77a41ff583(state, local_t2p_l22354_194c986482_0, local_t2p_l22355_4a44226f21_1) -> bool:
    "Generated function: fn_t2p_rt_electron_event_ts_state_1217____77a41ff583"
    global _linked_fn_t2p_rt_electron_event_ts_state_1217____77a41ff583, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_event_ts_state_1217____77a41ff583:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_event_ts_state_1217____77a41ff583 = True
    with state._heap.frame(state, (local_t2p_l22354_194c986482_0, local_t2p_l22355_4a44226f21_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22355_4a44226f21_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l22354_194c986482_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                    _stmt_stack[-1].append(value_9)
                    value_10 = local_t2p_l22355_4a44226f21_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10.tag != 7:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _stmt_stack[-1].append(value_11)
                    if not isinstance(value_9, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
                    value_12 = id(value_11) in value_9.entries
                    value_6 = value_12
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l22354_194c986482_0.get()
                        _stmt_stack[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l22355_4a44226f21_1.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16.tag != 7:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        _stmt_stack[-1].append(value_17)
                        if not isinstance(value_15, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_15.check(state._heap, value_17, 1, "t2p: invalid weak-table handle")
                        value_18 = _roots.keep(value_15.entries.get(id(value_17)))
                        if value_18 is None:
                            value_19 = False
                        else:
                            value_19 = value_18[1]
                        value_20 = _roots.keep(value_19)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("Illegal invocation: Function must be called on an object of type Event")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_21)
                _stmt_stack[-1].append(value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345 = False
def fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345(state, local_t2p_l22356_1c88e89fb9_0):
    "Generated function: fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345"
    global _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345 = True
    with state._heap.frame(state, (local_t2p_l22356_1c88e89fb9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l22356_1c88e89fb9_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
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
                local_t2p_l22357_bb2802fdab_11 = value_11
                _roots.scopes[-1].append(local_t2p_l22357_bb2802fdab_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l22357_bb2802fdab_11
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 == 7
                if value_15:
                    try:
                        value_16 = None
                        try:
                            value_18 = local_t2p_l22357_bb2802fdab_11
                            if value_18.tag != 7:
                                raise PortableFault(1, None)
                            value_19 = value_18._read(0)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_17 = value_20
                        except PortableFault as value_21:
                            value_16 = value_21
                            value_17 = None
                        if value_16 is not None:
                            raise value_16
                        value_17._cell(10).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l22356_1c88e89fb9_0.get()
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l22357_bb2802fdab_11
                        if value_25.tag != 7:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        _stmt_stack[-1].append(value_26)
                        if not isinstance(value_24, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_24.check(state._heap, value_26, 1, "t2p: invalid weak-table handle")
                        value_24.set_entry(value_26, False)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l22357_bb2802fdab_11
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _roots.operands[0].append(value_28)
                return value_28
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

_linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2 = False
def fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2(state):
    "Generated function: fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2"
    global _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2, unit_232313f05355, unit_4c5cef84dd7f, unit_6ec0dbd18efc, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_theme_metadata_a357ab6fc9 as unit_4c5cef84dd7f
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_1)
                        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _roots.keep(_WeakMap(state._heap))
                        value_4 = _roots.keep(Type_t2p_rt_electron_event_ts_JsElectronEvent_cec179171b(value_1, value_2, value_3))
                        local_t2p_l22358_1cdeafe3e4_4 = _roots.bind(_Cell(value_4))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l22358_1cdeafe3e4_4)
                    value_7 = value_6
                local_t2p_l22359_0d79a67ed9_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l22359_0d79a67ed9_7.get()
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = _Cell("Event")
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l22359_0d79a67ed9_7.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39, invoke, clone, state._function_code(fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_14, value_21)
                _stmt_stack[-1].append(value_22)
                if value_9 is not None:
                    raise value_9
                value_10._cell(0).value = _storage._store_722c8d56560652(value_10._cell(0).value, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l22359_0d79a67ed9_7.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("prototype")
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l22359_0d79a67ed9_7.get()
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
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(False)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_27, value_28, value_33, value_34, value_35, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = _Cell("Event.prototype.preventDefault")
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l22359_0d79a67ed9_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        return value_41(value_43)
                    return _Function(fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a, invoke, clone, state._function_code(fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a), (state, capture0,))
                value_44 = _roots.keep(value_41(value_40))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_38, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l22360_00367bfc00_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = _Cell("Event.prototype.defaultPrevented.get")
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l22359_0d79a67ed9_7.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        return value_51(value_53)
                    return _Function(fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c, invoke, clone, state._function_code(fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c), (state, capture0,))
                value_54 = _roots.keep(value_51(value_50))
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_48, value_55)
                _stmt_stack[-1].append(value_56)
                local_t2p_l22361_e746927d68_56 = _roots.bind(_Cell(value_56))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = unit_4c5cef84dd7f.fn_t2p_rt_electron_theme_metadata_ts_jsThem_239adc1645(state)
                _stmt_stack[-1].append(value_58)
                local_t2p_l22362_5aabc28d29_58 = value_58
                _roots.scopes[-1].append(local_t2p_l22362_5aabc28d29_58)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l22363_762d781230_59 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_61 = local_t2p_l22363_762d781230_59
                            value_62 = local_t2p_l22362_5aabc28d29_58
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            value_64 = len(value_63.cells)
                            value_65 = int(value_64) & ((1 << 64) - 1)
                            value_66 = float(value_65)
                            value_67 = value_61 < value_66
                            value_68 = value_67
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_68:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_69 = local_t2p_l22362_5aabc28d29_58
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    value_71 = local_t2p_l22363_762d781230_59
                                    value_72 = value_71
                                    if math.isnan(value_72):
                                        value_72 = 0
                                    elif math.isinf(value_72):
                                        value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                    else:
                                        value_72 = int(value_72)
                                    value_73 = int(value_72) & ((1 << 64) - 1)
                                    if value_73 < 0 or value_73 >= len(value_70.cells):
                                        raise PortableFault(1, None)
                                    value_74 = value_70.cells[value_73].get()
                                    local_t2p_l22364_fe6942447f_74 = _roots.bind(_Cell(value_74))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_76 = local_t2p_l22364_fe6942447f_74.get()
                                    _stmt_stack[-1].append(value_76)
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                                    value_79 = value_78 == "Event.prototype"
                                    if value_79:
                                        def value_80():
                                            nonlocal local_t2p_l22363_762d781230_59
                                            with _roots.heap.statement_context:
                                                value_81 = local_t2p_l22364_fe6942447f_74.get()
                                                _stmt_stack[-1].append(value_81)
                                                if value_81 is None:
                                                    raise PortableFault(1, None)
                                                value_82 = value_81.get()
                                                _stmt_stack[-1].append(value_82)
                                                value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                                                value_84 = value_83 == "defaultPrevented"
                                                if value_84:
                                                    with _roots.heap.statement_context:
                                                        value_85 = local_t2p_l22359_0d79a67ed9_7.get()
                                                        _stmt_stack[-1].append(value_85)
                                                        if value_85 is None:
                                                            raise PortableFault(1, None)
                                                        value_86 = value_85.get()
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
                                                        _stmt_stack[-1].append(value_87)
                                                        value_88 = _storage._copy_722c8d56560652(value_87, False)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = _Cell(value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = local_t2p_l22364_fe6942447f_74.get()
                                                        _stmt_stack[-1].append(value_90)
                                                        if value_90 is None:
                                                            raise PortableFault(1, None)
                                                        value_91 = value_90.get()
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                                                        value_93 = _Cell(value_92)
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = local_t2p_l22361_e746927d68_56.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _storage._copy_722c8d56560652(value_94, False)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = _Cell(value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = local_t2p_l22364_fe6942447f_74.get()
                                                        _stmt_stack[-1].append(value_99)
                                                        if value_99 is None:
                                                            raise PortableFault(1, None)
                                                        value_100 = value_99.get()
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = (value_100._fields[2].get() if value_100._addressed & (1 << 2) else value_100._fields[2])
                                                        value_102 = _Cell(value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = local_t2p_l22364_fe6942447f_74.get()
                                                        _stmt_stack[-1].append(value_103)
                                                        if value_103 is None:
                                                            raise PortableFault(1, None)
                                                        value_104 = value_103.get()
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = (value_104._fields[3].get() if value_104._addressed & (1 << 3) else value_104._fields[3])
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_89, value_93, value_96, value_98, value_102, value_106)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_108 = local_t2p_l22359_0d79a67ed9_7.get()
                                                        _stmt_stack[-1].append(value_108)
                                                        if value_108 is None:
                                                            raise PortableFault(1, None)
                                                        value_109 = value_108.get()
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = (value_109._fields[1].get() if value_109._addressed & (1 << 1) else value_109._fields[1])
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _storage._copy_722c8d56560652(value_110, False)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = _Cell(value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = local_t2p_l22364_fe6942447f_74.get()
                                                        _stmt_stack[-1].append(value_113)
                                                        if value_113 is None:
                                                            raise PortableFault(1, None)
                                                        value_114 = value_113.get()
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = (value_114._fields[1].get() if value_114._addressed & (1 << 1) else value_114._fields[1])
                                                        value_116 = _Cell(value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = local_t2p_l22364_fe6942447f_74.get()
                                                        _stmt_stack[-1].append(value_117)
                                                        if value_117 is None:
                                                            raise PortableFault(1, None)
                                                        value_118 = value_117.get()
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = (value_118._fields[1].get() if value_118._addressed & (1 << 1) else value_118._fields[1])
                                                        value_120 = value_119 == "constructor"
                                                        if value_120:
                                                            value_122 = local_t2p_l22359_0d79a67ed9_7.get()
                                                            _stmt_stack[-1].append(value_122)
                                                            if value_122 is None:
                                                                raise PortableFault(1, None)
                                                            value_123 = value_122.get()
                                                            _stmt_stack[-1].append(value_123)
                                                            value_124 = (value_123._fields[0].get() if value_123._addressed & (1 << 0) else value_123._fields[0])
                                                            _stmt_stack[-1].append(value_124)
                                                            value_125 = _storage._copy_722c8d56560652(value_124, False)
                                                            _stmt_stack[-1].append(value_125)
                                                            value_121 = value_125
                                                        else:
                                                            value_126 = local_t2p_l22360_00367bfc00_46.get()
                                                            _stmt_stack[-1].append(value_126)
                                                            value_127 = _storage._copy_722c8d56560652(value_126, False)
                                                            _stmt_stack[-1].append(value_127)
                                                            value_121 = value_127
                                                        value_128 = _Cell(value_121)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = local_t2p_l22364_fe6942447f_74.get()
                                                        _stmt_stack[-1].append(value_129)
                                                        if value_129 is None:
                                                            raise PortableFault(1, None)
                                                        value_130 = value_129.get()
                                                        _stmt_stack[-1].append(value_130)
                                                        value_131 = (value_130._fields[2].get() if value_130._addressed & (1 << 2) else value_130._fields[2])
                                                        value_132 = _Cell(value_131)
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = local_t2p_l22364_fe6942447f_74.get()
                                                        _stmt_stack[-1].append(value_133)
                                                        if value_133 is None:
                                                            raise PortableFault(1, None)
                                                        value_134 = value_133.get()
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = (value_134._fields[4].get() if value_134._addressed & (1 << 4) else value_134._fields[4])
                                                        value_136 = _Cell(value_135)
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = local_t2p_l22364_fe6942447f_74.get()
                                                        _stmt_stack[-1].append(value_137)
                                                        if value_137 is None:
                                                            raise PortableFault(1, None)
                                                        value_138 = value_137.get()
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = (value_138._fields[3].get() if value_138._addressed & (1 << 3) else value_138._fields[3])
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_112, value_116, value_128, value_132, value_136, value_140)
                                        value_80()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_142 = local_t2p_l22363_762d781230_59
                                value_143 = value_142 + 1.0
                                local_t2p_l22363_762d781230_59 = value_143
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
                value_144 = local_t2p_l22359_0d79a67ed9_7.get()
                _roots.operands[0].append(value_144)
                return value_144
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

def fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39(state, local_t2p_l22365_55d7f8a352_0, local_t2p_l22366_a4e21a3f77_1, local_t2p_l22367_b0cd016294_2, local_t2p_l22368_70716bcc38_3, local_t2p_l22369_8eef6aca21_4):
    "Generated function: fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39"
    with state._heap.frame(state, (local_t2p_l22365_55d7f8a352_0, local_t2p_l22366_a4e21a3f77_1, local_t2p_l22367_b0cd016294_2, local_t2p_l22368_70716bcc38_3, local_t2p_l22369_8eef6aca21_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l22365_55d7f8a352_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345(state, value_7)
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

_linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a = False
def fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a(state, local_t2p_l22370_6062959af5_0, local_t2p_l22371_904ac3ce39_1, local_t2p_l22372_2af1a645d4_2, local_t2p_l22373_d7e86c495a_3, local_t2p_l22374_d4d995efc4_4):
    "Generated function: fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a"
    global _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a = True
    with state._heap.frame(state, (local_t2p_l22370_6062959af5_0, local_t2p_l22371_904ac3ce39_1, local_t2p_l22372_2af1a645d4_2, local_t2p_l22373_d7e86c495a_3, local_t2p_l22374_d4d995efc4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l22370_6062959af5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l22373_d7e86c495a_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_electron_event_ts_state_1217____77a41ff583(state, value_7, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l22373_d7e86c495a_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                value_14 = value_13 == 7
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l22370_6062959af5_0.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l22373_d7e86c495a_3.get()
                        _stmt_stack[-1].append(value_18)
                        if value_18.tag != 7:
                            raise PortableFault(1, None)
                        value_19 = value_18._read(0)
                        _stmt_stack[-1].append(value_19)
                        if not isinstance(value_17, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_17.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
                        value_17.set_entry(value_19, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

_linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c = False
def fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c(state, local_t2p_l22375_39a2d76138_0, local_t2p_l22376_dc126e37d8_1, local_t2p_l22377_53f27543b5_2, local_t2p_l22378_20590e658b_3, local_t2p_l22379_4b0f0f34ed_4):
    "Generated function: fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c"
    global _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c = True
    with state._heap.frame(state, (local_t2p_l22375_39a2d76138_0, local_t2p_l22376_dc126e37d8_1, local_t2p_l22377_53f27543b5_2, local_t2p_l22378_20590e658b_3, local_t2p_l22379_4b0f0f34ed_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l22375_39a2d76138_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l22378_20590e658b_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_electron_event_ts_state_1217____77a41ff583(state, value_7, value_10)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_12)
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
