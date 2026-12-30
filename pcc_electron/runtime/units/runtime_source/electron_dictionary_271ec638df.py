# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_dictionary_ts_Dictionary_a0bb691a50(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636343639363337343639366636653631373237393566373437335f73343436393633373436393666366536313732373935373631366336623566333133393333"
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
def fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e(state, local_t2p_l23104_a57510c88f_0, local_t2p_l23105_e610902536_1, local_t2p_l23106_dc3647703f_2):
    "Generated function: fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e"
    global _linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e = True
    with state._heap.frame(state, (local_t2p_l23104_a57510c88f_0, local_t2p_l23105_e610902536_1, local_t2p_l23106_dc3647703f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l23106_dc3647703f_2.get()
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
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_8)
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
                    value_12 = local_t2p_l23106_dc3647703f_2.get()
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                value_15 = local_t2p_l23106_dc3647703f_2.get()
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
                            value_21 = local_t2p_l23104_a57510c88f_0.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _storage._copy_722c8d56560652(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l23105_e610902536_1.get()
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, value_25)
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
                    except _Thrown as value_20:
                        if value_20.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l23107_6de61df787_26 = _roots.bind(_Cell(value_20.value))
                                _stmt_stack.append([])
                                try:
                                    value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_28)
                                    raise _Return(value_28)
                                except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, local_t2p_l23108_150d12f832_0, local_t2p_l23109_61d9aec927_1, local_t2p_l23110_71e23e00e4_2, local_t2p_l23111_89e6c38b51_3) -> None:
    "Generated function: fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497"
    global _linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497 = True
    with state._heap.frame(state, (local_t2p_l23108_150d12f832_0, local_t2p_l23109_61d9aec927_1, local_t2p_l23110_71e23e00e4_2, local_t2p_l23111_89e6c38b51_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l23108_150d12f832_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 != 7
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l23108_150d12f832_0.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._copy_722c8d56560652(value_9, False)
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_11)
                    value_13 = value_12 == "function"
                    value_8 = value_13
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
                    local_t2p_l23112_0a25fe8be7_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_15 = local_t2p_l23112_0a25fe8be7_13
                            value_16 = local_t2p_l23111_89e6c38b51_3.get()
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_15 < value_22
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
                                value_25 = local_t2p_l23108_150d12f832_0.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _storage._copy_722c8d56560652(value_25, False)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l23111_89e6c38b51_3.get()
                                _stmt_stack[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l23112_0a25fe8be7_13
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
                                _stmt_stack[-1].append(value_35)
                                value_36 = _storage._copy_722c8d56560652(value_35, False)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_27, value_37)
                                if value_38:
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
                                value_39 = local_t2p_l23112_0a25fe8be7_13
                                value_40 = value_39 + 1.0
                                local_t2p_l23112_0a25fe8be7_13 = value_40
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
                value_41 = local_t2p_l23111_89e6c38b51_3.get()
                _stmt_stack[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = len(value_44.cells)
                value_46 = int(value_45) & ((1 << 64) - 1)
                value_47 = float(value_46)
                value_48 = value_47 >= 64.0
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = _Cell("t2p: Electron dictionary exceeds the selected nesting depth")
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_49)
                        _stmt_stack[-1].append(value_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_51 = local_t2p_l23111_89e6c38b51_3.get()
                _stmt_stack[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _stmt_stack[-1].append(value_52)
                value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                _stmt_stack[-1].append(value_53)
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l23108_150d12f832_0.get()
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_61 = local_t2p_l23108_150d12f832_0.get()
                                if value_61.tag != 7:
                                    raise PortableFault(1, None)
                                value_62 = value_61._read(0)
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                value_64 = (value_63._fields[6].get() if value_63._addressed & (1 << 6) else value_63._fields[6])
                                value_65 = _storage._copy_bd2038ed2e069f(value_64, False)
                                local_t2p_l23113_804930b6df_65 = value_65
                                _roots.scopes[-1].append(local_t2p_l23113_804930b6df_65)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_67 = local_t2p_l23113_804930b6df_65
                                value_68 = _storage._read_tag_bd2038ed2e069f(value_67, _roots.operands[-1])
                                value_69 = value_68 == 3
                                if value_69:
                                    with _roots.heap.statement_context:
                                        def value_70():
                                            try:
                                                local_t2p_l23114_83a2d681b8_70 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    with _roots.heap.statement_context:
                                                        value_72 = local_t2p_l23114_83a2d681b8_70
                                                        value_73 = local_t2p_l23108_150d12f832_0.get()
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = _storage._copy_722c8d56560652(value_73, False)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_75)
                                                        value_77 = value_72 < value_76
                                                        value_78 = value_77
                                                    if not value_78:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_79 = local_t2p_l23108_150d12f832_0.get()
                                                            _stmt_stack[-1].append(value_79)
                                                            value_80 = _storage._copy_722c8d56560652(value_79, False)
                                                            _stmt_stack[-1].append(value_80)
                                                            value_81 = _Cell(value_80)
                                                            _stmt_stack[-1].append(value_81)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_82 = local_t2p_l23114_83a2d681b8_70
                                                                    local_t2p_l23115_263f89b202_82 = value_82
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_84 = local_t2p_l23115_263f89b202_82
                                                                value_85 = value_84 == 0.0
                                                                if value_85:
                                                                    value_86 = "0"
                                                                else:
                                                                    value_87 = local_t2p_l23115_263f89b202_82
                                                                    value_88 = _roots.keep(_t2p_float_text(value_87, 64, "Decimal"))
                                                                    value_86 = value_88
                                                                value_89 = _roots.keep(value_86)
                                                            value_90 = "" + value_89
                                                            value_91 = _Cell(value_90)
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = local_t2p_l23111_89e6c38b51_3.get()
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = _Cell(value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e(state, value_81, value_91, value_93)
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = _Cell(value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = local_t2p_l23109_61d9aec927_1.get()
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = _storage._copy_722c8d56560652(value_96, False)
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = _Cell(value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = _Cell(False)
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = local_t2p_l23111_89e6c38b51_3.get()
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = _Cell(value_100)
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, value_95, value_98, value_99, value_101)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_103 = local_t2p_l23114_83a2d681b8_70
                                                            value_104 = value_103 + 1.0
                                                            local_t2p_l23114_83a2d681b8_70 = value_104
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_70()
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
                                value_105 = local_t2p_l23113_804930b6df_65
                                value_106 = _storage._read_tag_bd2038ed2e069f(value_105, _roots.operands[-1])
                                value_107 = value_106 != 0
                                if value_107:
                                    _stmt_stack.append([])
                                    try:
                                        value_108 = _Cell("t2p: Electron dictionary object needs its native V8 value conversion")
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_108)
                                        _stmt_stack[-1].append(value_109)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_110 = local_t2p_l23108_150d12f832_0.get()
                                _stmt_stack[-1].append(value_110)
                                value_111 = _storage._copy_722c8d56560652(value_110, False)
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = unit_8bbb157562b1.fn_t2p_rt_core_ts_ownKeys_320396____fcba113154(state, value_112)
                                _stmt_stack[-1].append(value_113)
                                local_t2p_l23116_a8906a4338_113 = _roots.bind(_Cell(value_113))
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l23117_a54bac0378_114 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_116 = local_t2p_l23117_a54bac0378_114
                                            value_117 = local_t2p_l23116_a8906a4338_113.get()
                                            if value_117 is None:
                                                raise PortableFault(1, None)
                                            value_118 = value_117.get()
                                            value_119 = len(value_118.cells)
                                            value_120 = int(value_119) & ((1 << 64) - 1)
                                            value_121 = float(value_120)
                                            value_122 = value_116 < value_121
                                            value_123 = value_122
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_123:
                                            break
                                        try:
                                            def value_124():
                                                nonlocal local_t2p_l23117_a54bac0378_114
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_125 = local_t2p_l23116_a8906a4338_113.get()
                                                        if value_125 is None:
                                                            raise PortableFault(1, None)
                                                        value_126 = value_125.get()
                                                        value_127 = local_t2p_l23117_a54bac0378_114
                                                        value_128 = value_127
                                                        if math.isnan(value_128):
                                                            value_128 = 0
                                                        elif math.isinf(value_128):
                                                            value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                                                        else:
                                                            value_128 = int(value_128)
                                                        value_129 = int(value_128) & ((1 << 64) - 1)
                                                        if value_129 < 0 or value_129 >= len(value_126.cells):
                                                            raise PortableFault(1, None)
                                                        value_130 = value_126.cells[value_129].get()
                                                        local_t2p_l23118_3087e2d7c1_130 = value_130
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_132 = local_t2p_l23108_150d12f832_0.get()
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = _storage._copy_722c8d56560652(value_132, False)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = _Cell(value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = local_t2p_l23118_3087e2d7c1_130
                                                        value_136 = _Cell(value_135)
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = local_t2p_l23111_89e6c38b51_3.get()
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e(state, value_134, value_136, value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        local_t2p_l23119_3924b498db_139 = value_139
                                                        _roots.scopes[-1].append(local_t2p_l23119_3924b498db_139)
                                                    with _roots.heap.statement_context:
                                                        value_141 = local_t2p_l23110_71e23e00e4_2.get()
                                                        value_142 = value_141
                                                        if value_141:
                                                            value_143 = local_t2p_l23119_3924b498db_139
                                                            value_144 = _storage._read_tag_722c8d56560652(value_143, _roots.operands[-1])
                                                            value_145 = value_144 == 4
                                                            value_146 = value_145
                                                            if not value_145:
                                                                value_147 = local_t2p_l23119_3924b498db_139
                                                                value_148 = _storage._read_tag_722c8d56560652(value_147, _roots.operands[-1])
                                                                value_149 = value_148 == 2
                                                                value_146 = value_149
                                                            value_150 = value_146
                                                            if not value_146:
                                                                value_151 = local_t2p_l23119_3924b498db_139
                                                                value_152 = _storage._read_tag_722c8d56560652(value_151, _roots.operands[-1])
                                                                value_153 = value_152 == 3
                                                                value_150 = value_153
                                                            value_154 = value_150
                                                            if not value_150:
                                                                value_155 = local_t2p_l23119_3924b498db_139
                                                                value_156 = _storage._read_tag_722c8d56560652(value_155, _roots.operands[-1])
                                                                value_157 = value_156 == 1
                                                                value_154 = value_157
                                                            value_142 = value_154
                                                        if value_142:
                                                            with _roots.heap.statement_context:
                                                                value_158 = local_t2p_l23109_61d9aec927_1.get()
                                                                _stmt_stack[-1].append(value_158)
                                                                value_159 = _storage._copy_722c8d56560652(value_158, False)
                                                                _stmt_stack[-1].append(value_159)
                                                                value_160 = _Cell(value_159)
                                                                _stmt_stack[-1].append(value_160)
                                                                value_161 = local_t2p_l23118_3087e2d7c1_130
                                                                value_162 = _Cell(value_161)
                                                                _stmt_stack[-1].append(value_162)
                                                                value_163 = local_t2p_l23119_3924b498db_139
                                                                value_164 = _storage._copy_722c8d56560652(value_163, False)
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = _Cell(value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_160, value_162, value_165)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_167 = local_t2p_l23119_3924b498db_139
                                                        value_168 = _storage._copy_722c8d56560652(value_167, False)
                                                        _stmt_stack[-1].append(value_168)
                                                        value_169 = _Cell(value_168)
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = local_t2p_l23109_61d9aec927_1.get()
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = _storage._copy_722c8d56560652(value_170, False)
                                                        _stmt_stack[-1].append(value_171)
                                                        value_172 = _Cell(value_171)
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = _Cell(False)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = local_t2p_l23111_89e6c38b51_3.get()
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = _Cell(value_174)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, value_169, value_172, value_173, value_175)
                                            value_124()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_177():
                                                nonlocal local_t2p_l23117_a54bac0378_114
                                                try:
                                                    value_178 = local_t2p_l23117_a54bac0378_114
                                                    value_179 = value_178 + 1.0
                                                    local_t2p_l23117_a54bac0378_114 = value_179
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_177()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                    except _Thrown as value_60:
                        raise
                except BaseException as value_60:
                    value_59 = value_60
                if not isinstance(value_59, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_59):
                            _stmt_stack.append([])
                            try:
                                value_180 = local_t2p_l23111_89e6c38b51_3.get()
                                _stmt_stack[-1].append(value_180)
                                if value_180 is None:
                                    raise PortableFault(1, None)
                                value_181 = value_180.get()
                                _stmt_stack[-1].append(value_181)
                                value_182 = (value_181._fields[0].get() if value_181._addressed & (1 << 0) else value_181._fields[0])
                                _stmt_stack[-1].append(value_182)
                                if value_182 is None:
                                    raise PortableFault(1, None)
                                value_183 = value_182.get()
                                _stmt_stack[-1].append(value_183)
                                value_184 = len(value_183.cells)
                                value_185 = int(value_184) & ((1 << 64) - 1)
                                value_186 = value_185 > 0
                                if value_186:
                                    _stmt_stack.append([])
                                    try:
                                        value_187 = local_t2p_l23111_89e6c38b51_3.get()
                                        _stmt_stack[-1].append(value_187)
                                        if value_187 is None:
                                            raise PortableFault(1, None)
                                        value_188 = value_187.get()
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = (value_188._fields[0].get() if value_188._addressed & (1 << 0) else value_188._fields[0])
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = local_t2p_l23111_89e6c38b51_3.get()
                                        _stmt_stack[-1].append(value_190)
                                        if value_190 is None:
                                            raise PortableFault(1, None)
                                        value_191 = value_190.get()
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = (value_191._fields[0].get() if value_191._addressed & (1 << 0) else value_191._fields[0])
                                        _stmt_stack[-1].append(value_192)
                                        if value_192 is None:
                                            raise PortableFault(1, None)
                                        value_193 = value_192.get()
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = len(value_193.cells)
                                        value_195 = int(value_194) & ((1 << 64) - 1)
                                        value_196 = value_195 - 1
                                        value_197 = int(value_196) & ((1 << 64) - 1)
                                        if value_189 is None:
                                            raise PortableFault(1, None)
                                        value_198 = value_189.get()
                                        _stmt_stack[-1].append(value_198)
                                        if value_197 < 0 or value_197 > len(value_198.cells):
                                            raise PortableFault(1, None)
                                        for value_199 in value_198.cells[value_197:]:
                                            value_199.clear()
                                        del value_198.cells[value_197:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                    except BaseException as value_60:
                        value_59 = value_60
                if value_59 is not None:
                    raise value_59
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55 = False
def fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55(state, local_t2p_l23120_06e25040db_0):
    "Generated function: fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55"
    global _linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55 = True
    with state._heap.frame(state, (local_t2p_l23120_06e25040db_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l23121_fc0962fa21_8 = value_8
                _roots.scopes[-1].append(local_t2p_l23121_fc0962fa21_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l23120_06e25040db_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l23121_fc0962fa21_8
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l23122_008d08ea89_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l23122_008d08ea89_17)
                            value_20 = value_19
                        value_21 = _roots.keep(Type_t2p_rt_electron_dictionary_ts_Dictionary_a0bb691a50(value_20, 65536.0))
                        local_t2p_l23123_2ebf49965c_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l23123_2ebf49965c_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, value_12, value_15, value_16, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l23121_fc0962fa21_8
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
