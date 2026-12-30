# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_dictionary_ts_Dictionary_a0bb691a50(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f64696374696f6e6172795f7473_s44696374696f6e61727957616c6b5f313933"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_path_a0af9f865b(self):
        return self._cell(0)

    @property
    def _slot_remaining_43e3ece73f(self):
        return self._cell(1)

_linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e = False
def fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2):
    "Generated function: fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e"
    global _linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2_2f5406a576_2.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                value_7 = value_6 <= 0.0
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: Electron dictionary exceeds the selected traversal budget")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        raise _Return(value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = None
                try:
                    value_12 = local_t2p_l2_2f5406a576_2.get()
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                value_15 = local_t2p_l2_2f5406a576_2.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = value_17 - 1.0
                if value_10 is not None:
                    raise value_10
                value_11._cell(1).value = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l0_f2d30b3280_0.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l1_135d58562b_1.get()
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_24)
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
                    except _Thrown as value_20:
                        if value_20.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l3_4724bf89c3_25 = _roots.bind(_Cell(value_20.value))
                                _stmt_stack.append([])
                                try:
                                    value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_27)
                                    raise _Return(value_27)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_20:
                    value_19 = value_20
                if not isinstance(value_19, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_19):
                            pass
                    except BaseException as value_20:
                        value_19 = value_20
                if value_19 is not None:
                    raise value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497 = False
def fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3) -> None:
    "Generated function: fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497"
    global _linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497 = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 != 7
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l4_683efe3e44_0.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_10)
                    value_12 = value_11 == "function"
                    value_8 = value_12
                if value_8:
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
                try:
                    local_t2p_l8_73d7c64049_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_14 = local_t2p_l8_73d7c64049_12
                            value_15 = local_t2p_l7_cf2c831fd4_3.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_14 < value_21
                            value_23 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_23:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l4_683efe3e44_0.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l7_cf2c831fd4_3.get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                                _stmt_stack[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l8_73d7c64049_12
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
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_25, value_34)
                                if value_35:
                                    with _roots.heap.statement_context:
                                        raise _Return(None)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_36 = local_t2p_l8_73d7c64049_12
                                value_37 = value_36 + 1.0
                                local_t2p_l8_73d7c64049_12 = value_37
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
                value_38 = local_t2p_l7_cf2c831fd4_3.get()
                _stmt_stack[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _stmt_stack[-1].append(value_39)
                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                _stmt_stack[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = len(value_41.cells)
                value_43 = int(value_42) & ((1 << 64) - 1)
                value_44 = float(value_43)
                value_45 = value_44 >= 64.0
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = _Cell("t2p: Electron dictionary exceeds the selected nesting depth")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_46)
                        _stmt_stack[-1].append(value_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_48 = local_t2p_l7_cf2c831fd4_3.get()
                _stmt_stack[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                _stmt_stack[-1].append(value_50)
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_52)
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
            with _roots.heap.statement_context:
                value_55 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_57 = local_t2p_l4_683efe3e44_0.get()
                                if value_57.tag != 7:
                                    raise PortableFault(1, None)
                                value_58 = value_57._read(0)
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58.get()
                                value_60 = (value_59._fields[5].get() if value_59._addressed & (1 << 5) else value_59._fields[5])
                                value_61 = _storage._copy_1ace6f09ebc9cd(value_60, False)
                                local_t2p_l9_48b1474cb7_61 = value_61
                                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_61)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_63 = local_t2p_l9_48b1474cb7_61
                                value_64 = _storage._read_tag_1ace6f09ebc9cd(value_63, _roots.operands[-1])
                                value_65 = value_64 == 3
                                if value_65:
                                    with _roots.heap.statement_context:
                                        def value_66():
                                            try:
                                                local_t2p_l10_bfb1783f2d_66 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    with _roots.heap.statement_context:
                                                        value_68 = local_t2p_l10_bfb1783f2d_66
                                                        value_69 = local_t2p_l4_683efe3e44_0.get()
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _Cell(value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_70)
                                                        value_72 = value_68 < value_71
                                                        value_73 = value_72
                                                    if not value_73:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_74 = local_t2p_l4_683efe3e44_0.get()
                                                            _stmt_stack[-1].append(value_74)
                                                            value_75 = _Cell(value_74)
                                                            _stmt_stack[-1].append(value_75)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_76 = local_t2p_l10_bfb1783f2d_66
                                                                    local_t2p_l11_3de17e38ad_76 = value_76
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_78 = local_t2p_l11_3de17e38ad_76
                                                                value_79 = value_78 == 0.0
                                                                if value_79:
                                                                    value_80 = "0"
                                                                else:
                                                                    value_81 = local_t2p_l11_3de17e38ad_76
                                                                    value_82 = _roots.keep(_t2p_float_text(value_81, 64, "Decimal"))
                                                                    value_80 = value_82
                                                                value_83 = _roots.keep(value_80)
                                                            value_84 = "" + value_83
                                                            value_85 = _Cell(value_84)
                                                            _stmt_stack[-1].append(value_85)
                                                            value_86 = local_t2p_l7_cf2c831fd4_3.get()
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = _Cell(value_86)
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e(state, value_75, value_85, value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = _Cell(value_88)
                                                            _stmt_stack[-1].append(value_89)
                                                            value_90 = local_t2p_l5_b0cb50bf84_1.get()
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = _Cell(value_90)
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = _Cell(False)
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = local_t2p_l7_cf2c831fd4_3.get()
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = _Cell(value_93)
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, value_89, value_91, value_92, value_94)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_96 = local_t2p_l10_bfb1783f2d_66
                                                            value_97 = value_96 + 1.0
                                                            local_t2p_l10_bfb1783f2d_66 = value_97
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_66()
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
                            _stmt_stack.append([])
                            try:
                                value_98 = local_t2p_l9_48b1474cb7_61
                                value_99 = _storage._read_tag_1ace6f09ebc9cd(value_98, _roots.operands[-1])
                                value_100 = value_99 != 0
                                if value_100:
                                    _stmt_stack.append([])
                                    try:
                                        value_101 = _Cell("t2p: Electron dictionary object needs its native V8 value conversion")
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_101)
                                        _stmt_stack[-1].append(value_102)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_103 = local_t2p_l4_683efe3e44_0.get()
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_de618a50001c.fn_t2p_rt_core_ts_ownKeys_316728____8feb3ef123(state, value_104)
                                _stmt_stack[-1].append(value_105)
                                local_t2p_l12_ce5cecb714_105 = _roots.bind(_Cell(value_105))
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l13_7c5e0b83ce_106 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_108 = local_t2p_l13_7c5e0b83ce_106
                                            value_109 = local_t2p_l12_ce5cecb714_105.get()
                                            if value_109 is None:
                                                raise PortableFault(1, None)
                                            value_110 = value_109.get()
                                            value_111 = len(value_110.cells)
                                            value_112 = int(value_111) & ((1 << 64) - 1)
                                            value_113 = float(value_112)
                                            value_114 = value_108 < value_113
                                            value_115 = value_114
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_115:
                                            break
                                        try:
                                            def value_116():
                                                nonlocal local_t2p_l13_7c5e0b83ce_106
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_117 = local_t2p_l12_ce5cecb714_105.get()
                                                        if value_117 is None:
                                                            raise PortableFault(1, None)
                                                        value_118 = value_117.get()
                                                        value_119 = local_t2p_l13_7c5e0b83ce_106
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
                                                        local_t2p_l14_1e0578a88a_122 = value_122
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_124 = local_t2p_l4_683efe3e44_0.get()
                                                        _stmt_stack[-1].append(value_124)
                                                        value_125 = _Cell(value_124)
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = local_t2p_l14_1e0578a88a_122
                                                        value_127 = _Cell(value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = local_t2p_l7_cf2c831fd4_3.get()
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = _Cell(value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e(state, value_125, value_127, value_129)
                                                        _stmt_stack[-1].append(value_130)
                                                        local_t2p_l15_c11a0aeb31_130 = value_130
                                                        _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_130)
                                                    with _roots.heap.statement_context:
                                                        value_132 = local_t2p_l6_67104717c4_2.get()
                                                        value_133 = value_132
                                                        if value_132:
                                                            value_134 = local_t2p_l15_c11a0aeb31_130
                                                            value_135 = value_134.tag
                                                            value_136 = value_135 == 4
                                                            value_137 = value_136
                                                            if not value_136:
                                                                value_138 = local_t2p_l15_c11a0aeb31_130
                                                                value_139 = value_138.tag
                                                                value_140 = value_139 == 2
                                                                value_137 = value_140
                                                            value_141 = value_137
                                                            if not value_137:
                                                                value_142 = local_t2p_l15_c11a0aeb31_130
                                                                value_143 = value_142.tag
                                                                value_144 = value_143 == 3
                                                                value_141 = value_144
                                                            value_145 = value_141
                                                            if not value_141:
                                                                value_146 = local_t2p_l15_c11a0aeb31_130
                                                                value_147 = value_146.tag
                                                                value_148 = value_147 == 1
                                                                value_145 = value_148
                                                            value_133 = value_145
                                                        if value_133:
                                                            with _roots.heap.statement_context:
                                                                value_149 = local_t2p_l5_b0cb50bf84_1.get()
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = local_t2p_l14_1e0578a88a_122
                                                                value_152 = _Cell(value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = local_t2p_l15_c11a0aeb31_130
                                                                value_154 = _Cell(value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_150, value_152, value_154)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_156 = local_t2p_l15_c11a0aeb31_130
                                                        value_157 = _Cell(value_156)
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = local_t2p_l5_b0cb50bf84_1.get()
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = _Cell(value_158)
                                                        _stmt_stack[-1].append(value_159)
                                                        value_160 = _Cell(False)
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = local_t2p_l7_cf2c831fd4_3.get()
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = _Cell(value_161)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, value_157, value_159, value_160, value_162)
                                            value_116()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_164():
                                                nonlocal local_t2p_l13_7c5e0b83ce_106
                                                try:
                                                    value_165 = local_t2p_l13_7c5e0b83ce_106
                                                    value_166 = value_165 + 1.0
                                                    local_t2p_l13_7c5e0b83ce_106 = value_166
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_164()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                    except _Thrown as value_56:
                        raise
                except BaseException as value_56:
                    value_55 = value_56
                if not isinstance(value_55, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_55):
                            _stmt_stack.append([])
                            try:
                                value_167 = local_t2p_l7_cf2c831fd4_3.get()
                                _stmt_stack[-1].append(value_167)
                                if value_167 is None:
                                    raise PortableFault(1, None)
                                value_168 = value_167.get()
                                _stmt_stack[-1].append(value_168)
                                value_169 = (value_168._fields[0].get() if value_168._addressed & (1 << 0) else value_168._fields[0])
                                _stmt_stack[-1].append(value_169)
                                if value_169 is None:
                                    raise PortableFault(1, None)
                                value_170 = value_169.get()
                                _stmt_stack[-1].append(value_170)
                                value_171 = len(value_170.cells)
                                value_172 = int(value_171) & ((1 << 64) - 1)
                                value_173 = value_172 > 0
                                if value_173:
                                    _stmt_stack.append([])
                                    try:
                                        value_174 = local_t2p_l7_cf2c831fd4_3.get()
                                        _stmt_stack[-1].append(value_174)
                                        if value_174 is None:
                                            raise PortableFault(1, None)
                                        value_175 = value_174.get()
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = (value_175._fields[0].get() if value_175._addressed & (1 << 0) else value_175._fields[0])
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = local_t2p_l7_cf2c831fd4_3.get()
                                        _stmt_stack[-1].append(value_177)
                                        if value_177 is None:
                                            raise PortableFault(1, None)
                                        value_178 = value_177.get()
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = (value_178._fields[0].get() if value_178._addressed & (1 << 0) else value_178._fields[0])
                                        _stmt_stack[-1].append(value_179)
                                        if value_179 is None:
                                            raise PortableFault(1, None)
                                        value_180 = value_179.get()
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = len(value_180.cells)
                                        value_182 = int(value_181) & ((1 << 64) - 1)
                                        value_183 = value_182 - 1
                                        value_184 = int(value_183) & ((1 << 64) - 1)
                                        if value_176 is None:
                                            raise PortableFault(1, None)
                                        value_185 = value_176.get()
                                        _stmt_stack[-1].append(value_185)
                                        if value_184 < 0 or value_184 > len(value_185.cells):
                                            raise PortableFault(1, None)
                                        for value_186 in value_185.cells[value_184:]:
                                            value_186.clear()
                                        del value_185.cells[value_184:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                    except BaseException as value_56:
                        value_55 = value_56
                if value_55 is not None:
                    raise value_55
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55 = False
def fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55(state, local_t2p_l16_0ee134e0ea_0):
    "Generated function: fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55"
    global _linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55, unit_232313f05355, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55 = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l17_abcbcd630c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l16_0ee134e0ea_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l17_abcbcd630c_8
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_15 = _Vector([], 0)
                                local_t2p_l18_8601e4b9fd_15 = _roots.bind(_Cell(value_15))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_17 = _roots.keep(local_t2p_l18_8601e4b9fd_15)
                            value_18 = value_17
                        value_19 = _roots.keep(Type_t2p_rt_electron_dictionary_ts_Dictionary_a0bb691a50(value_18, 65536.0))
                        local_t2p_l19_4c1a73dcb3_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l19_4c1a73dcb3_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, value_11, value_13, value_14, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l17_abcbcd630c_8
                _roots.operands[0].append(value_25)
                return value_25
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
