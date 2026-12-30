# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_native_values_ts_JsElect_70c04487e2(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636653631373436393736363535663736363136633735363537333566373437335f73346137333435366336353633373437323666366534353736363536653734353236353631366336643566333533303330"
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
def fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, local_t2p_l21933_c296f0f4b1_0, local_t2p_l21934_337e6905da_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b = True
    with state._heap.frame(state, (local_t2p_l21933_c296f0f4b1_0, local_t2p_l21934_337e6905da_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21933_c296f0f4b1_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l21933_c296f0f4b1_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l21933_c296f0f4b1_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l21933_c296f0f4b1_0.get()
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
                value_20 = local_t2p_l21934_337e6905da_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_6, value_10, value_14, value_18, value_19, value_21)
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
def fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8(state, local_t2p_l21935_1e677aeaec_0, local_t2p_l21936_3b126ac365_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8, unit_978244ecfe9e, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8 = True
    with state._heap.frame(state, (local_t2p_l21935_1e677aeaec_0, local_t2p_l21936_3b126ac365_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_c1a906dfc78e.fn_t2p_rt_electron_image_tray_metadata_ts_j_e68fa6f4a1(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l21937_b5a3e34eca_3 = value_3
                _roots.scopes[-1].append(local_t2p_l21937_b5a3e34eca_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l21938_0757e49400_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l21938_0757e49400_4
                            value_7 = local_t2p_l21937_b5a3e34eca_3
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
                                    value_14 = local_t2p_l21937_b5a3e34eca_3
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = local_t2p_l21938_0757e49400_4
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
                                    local_t2p_l21939_b57bbf858e_19 = _roots.bind(_Cell(value_19))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l21939_b57bbf858e_19.get()
                                    _stmt_stack[-1].append(value_21)
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                    value_24 = local_t2p_l21935_1e677aeaec_0.get()
                                    value_25 = value_23 == value_24
                                    if value_25:
                                        def value_26():
                                            nonlocal local_t2p_l21938_0757e49400_4
                                            with _roots.heap.statement_context:
                                                value_27 = local_t2p_l21939_b57bbf858e_19.get()
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = _Cell(value_27)
                                                _stmt_stack[-1].append(value_28)
                                                value_29 = local_t2p_l21936_3b126ac365_1.get()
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
                                value_32 = local_t2p_l21938_0757e49400_4
                                value_33 = value_32 + 1.0
                                local_t2p_l21938_0757e49400_4 = value_33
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
                value_34 = local_t2p_l21935_1e677aeaec_0.get()
                value_35 = "t2p: native desktop callable metadata is absent: " + value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_36)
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

def fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, local_t2p_l21940_c9de117cf8_0, local_t2p_l21941_6575c62c20_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b"
    with state._heap.frame(state, (local_t2p_l21940_c9de117cf8_0, local_t2p_l21941_6575c62c20_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21940_c9de117cf8_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l21941_6575c62c20_1.get()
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
def fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, local_t2p_l21942_1db5b9ac64_0, local_t2p_l21943_8eb3f7aa76_1, local_t2p_l21944_5db893d985_2, local_t2p_l21945_d9fe9a1692_3, local_t2p_l21946_cdbc020c7c_4, local_t2p_l21947_47719977b2_5) -> None:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2 = True
    with state._heap.frame(state, (local_t2p_l21942_1db5b9ac64_0, local_t2p_l21943_8eb3f7aa76_1, local_t2p_l21944_5db893d985_2, local_t2p_l21945_d9fe9a1692_3, local_t2p_l21946_cdbc020c7c_4, local_t2p_l21947_47719977b2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l21942_1db5b9ac64_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l21942_1db5b9ac64_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10.tag != 7:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l21943_8eb3f7aa76_1.get()
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l21944_5db893d985_2.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l21945_d9fe9a1692_3.get()
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l21946_cdbc020c7c_4.get()
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l21947_47719977b2_5.get()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_12, value_14, value_17, value_19, value_21, value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = _Cell("t2p: native desktop data owner is not an object")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_25)
                        _stmt_stack[-1].append(value_26)
                    except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, local_t2p_l21948_48731678f9_0, local_t2p_l21949_6e457d2978_1, local_t2p_l21950_0b9efea0ca_2, local_t2p_l21951_9e56a4aebd_3, local_t2p_l21952_3073284862_4, local_t2p_l21953_91b843f115_5) -> None:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79 = True
    with state._heap.frame(state, (local_t2p_l21948_48731678f9_0, local_t2p_l21949_6e457d2978_1, local_t2p_l21950_0b9efea0ca_2, local_t2p_l21951_9e56a4aebd_3, local_t2p_l21952_3073284862_4, local_t2p_l21953_91b843f115_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l21948_48731678f9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: native accessor owner is not an object")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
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
                value_12 = local_t2p_l21948_48731678f9_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12.tag != 7:
                    raise PortableFault(1, None)
                value_13 = value_12._read(0)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l21949_6e457d2978_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l21950_0b9efea0ca_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l21951_9e56a4aebd_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l21952_3073284862_4.get()
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_14, value_16, value_19, value_22, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l21954_1948956a4c_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l21954_1948956a4c_25
                            value_28 = local_t2p_l21948_48731678f9_0.get()
                            if value_28.tag != 7:
                                raise PortableFault(1, None)
                            value_29 = value_28._read(0)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_27 < value_35
                            value_37 = value_36
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_37:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_38 = local_t2p_l21948_48731678f9_0.get()
                                    if value_38.tag != 7:
                                        raise PortableFault(1, None)
                                    value_39 = value_38._read(0)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    value_43 = local_t2p_l21954_1948956a4c_25
                                    value_44 = value_43
                                    if math.isnan(value_44):
                                        value_44 = 0
                                    elif math.isinf(value_44):
                                        value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                    else:
                                        value_44 = int(value_44)
                                    value_45 = int(value_44) & ((1 << 64) - 1)
                                    if value_45 < 0 or value_45 >= len(value_42.cells):
                                        raise PortableFault(1, None)
                                    value_46 = value_42.cells[value_45].get()
                                    local_t2p_l21955_cb141762e6_46 = _roots.bind(_Cell(value_46))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_48 = local_t2p_l21955_cb141762e6_46.get()
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                                    value_51 = _storage._copy_722c8d56560652(value_50, False)
                                    local_t2p_l21956_431b190b5e_51 = value_51
                                    _roots.scopes[-1].append(local_t2p_l21956_431b190b5e_51)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_53 = local_t2p_l21956_431b190b5e_51
                                    value_54 = _storage._read_tag_722c8d56560652(value_53, _roots.operands[-1])
                                    value_55 = value_54 == 4
                                    value_56 = value_55
                                    if value_55:
                                        value_57 = local_t2p_l21956_431b190b5e_51
                                        if value_57.tag != 4:
                                            raise PortableFault(1, None)
                                        value_58 = value_57._read(0)
                                        value_59 = local_t2p_l21949_6e457d2978_1.get()
                                        value_60 = value_58 == value_59
                                        value_56 = value_60
                                    if value_56:
                                        def value_61():
                                            nonlocal local_t2p_l21954_1948956a4c_25
                                            try:
                                                value_62 = None
                                                try:
                                                    value_64 = local_t2p_l21955_cb141762e6_46.get()
                                                    if value_64 is None:
                                                        raise PortableFault(1, None)
                                                    value_65 = value_64.get()
                                                    value_63 = value_65
                                                except PortableFault as value_66:
                                                    value_62 = value_66
                                                    value_63 = None
                                                value_67 = local_t2p_l21953_91b843f115_5.get()
                                                if value_62 is not None:
                                                    raise value_62
                                                value_63._cell(7).value = value_67
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_61()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_68 = local_t2p_l21954_1948956a4c_25
                                value_69 = value_68 + 1.0
                                local_t2p_l21954_1948956a4c_25 = value_69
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
def fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, local_t2p_l21957_0dbef200b6_0, local_t2p_l21958_9a8c1c09ca_1, local_t2p_l21959_bf8b0cfb9b_2) -> None:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272 = True
    with state._heap.frame(state, (local_t2p_l21957_0dbef200b6_0, local_t2p_l21958_9a8c1c09ca_1, local_t2p_l21959_bf8b0cfb9b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_c1a906dfc78e.fn_t2p_rt_electron_image_tray_metadata_ts_j_a9af105135(state)
                _stmt_stack[-1].append(value_4)
                local_t2p_l21960_6ab102cc59_4 = value_4
                _roots.scopes[-1].append(local_t2p_l21960_6ab102cc59_4)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l21961_2e965d71bd_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = local_t2p_l21961_2e965d71bd_5
                            value_8 = local_t2p_l21960_6ab102cc59_4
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
                                    value_15 = local_t2p_l21960_6ab102cc59_4
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = local_t2p_l21961_2e965d71bd_5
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
                                    local_t2p_l21962_98cff1ca34_20 = _roots.bind(_Cell(value_20))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_22 = local_t2p_l21962_98cff1ca34_20.get()
                                    _stmt_stack[-1].append(value_22)
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                                    value_25 = local_t2p_l21958_9a8c1c09ca_1.get()
                                    value_26 = value_24 == value_25
                                    if value_26:
                                        def value_27():
                                            nonlocal local_t2p_l21961_2e965d71bd_5
                                            with _roots.heap.statement_context:
                                                value_28 = local_t2p_l21962_98cff1ca34_20.get()
                                                _stmt_stack[-1].append(value_28)
                                                if value_28 is None:
                                                    raise PortableFault(1, None)
                                                value_29 = value_28.get()
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = (value_29._fields[5].get() if value_29._addressed & (1 << 5) else value_29._fields[5])
                                                if value_30:
                                                    with _roots.heap.statement_context:
                                                        value_31 = local_t2p_l21957_0dbef200b6_0.get()
                                                        _stmt_stack[-1].append(value_31)
                                                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                                                        _stmt_stack[-1].append(value_32)
                                                        value_33 = _Cell(value_32)
                                                        _stmt_stack[-1].append(value_33)
                                                        value_34 = local_t2p_l21962_98cff1ca34_20.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        if value_34 is None:
                                                            raise PortableFault(1, None)
                                                        value_35 = value_34.get()
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = local_t2p_l21959_bf8b0cfb9b_2.get()
                                                        _stmt_stack[-1].append(value_38)
                                                        value_39 = local_t2p_l21962_98cff1ca34_20.get()
                                                        _stmt_stack[-1].append(value_39)
                                                        if value_39 is None:
                                                            raise PortableFault(1, None)
                                                        value_40 = value_39.get()
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                                        value_42 = value_41 + ".get"
                                                        if value_38 is None:
                                                            raise PortableFault(1, None)
                                                        value_43 = value_38.invoke(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = _Cell(value_43)
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = local_t2p_l21959_bf8b0cfb9b_2.get()
                                                        _stmt_stack[-1].append(value_45)
                                                        value_46 = local_t2p_l21962_98cff1ca34_20.get()
                                                        _stmt_stack[-1].append(value_46)
                                                        if value_46 is None:
                                                            raise PortableFault(1, None)
                                                        value_47 = value_46.get()
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                                        value_49 = value_48 + ".set"
                                                        if value_45 is None:
                                                            raise PortableFault(1, None)
                                                        value_50 = value_45.invoke(value_49)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = _Cell(value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = local_t2p_l21962_98cff1ca34_20.get()
                                                        _stmt_stack[-1].append(value_52)
                                                        if value_52 is None:
                                                            raise PortableFault(1, None)
                                                        value_53 = value_52.get()
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                                                        value_55 = _Cell(value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = local_t2p_l21962_98cff1ca34_20.get()
                                                        _stmt_stack[-1].append(value_56)
                                                        if value_56 is None:
                                                            raise PortableFault(1, None)
                                                        value_57 = value_56.get()
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                                                        value_59 = _Cell(value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_33, value_37, value_44, value_51, value_55, value_59)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_61 = local_t2p_l21957_0dbef200b6_0.get()
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = _storage._copy_722c8d56560652(value_61, False)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = _Cell(value_62)
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = local_t2p_l21962_98cff1ca34_20.get()
                                                        _stmt_stack[-1].append(value_64)
                                                        if value_64 is None:
                                                            raise PortableFault(1, None)
                                                        value_65 = value_64.get()
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                                                        value_67 = _Cell(value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = local_t2p_l21959_bf8b0cfb9b_2.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = local_t2p_l21962_98cff1ca34_20.get()
                                                        _stmt_stack[-1].append(value_69)
                                                        if value_69 is None:
                                                            raise PortableFault(1, None)
                                                        value_70 = value_69.get()
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                                                        if value_68 is None:
                                                            raise PortableFault(1, None)
                                                        value_72 = value_68.invoke(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = _Cell(value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = local_t2p_l21962_98cff1ca34_20.get()
                                                        _stmt_stack[-1].append(value_74)
                                                        if value_74 is None:
                                                            raise PortableFault(1, None)
                                                        value_75 = value_74.get()
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = (value_75._fields[2].get() if value_75._addressed & (1 << 2) else value_75._fields[2])
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = local_t2p_l21962_98cff1ca34_20.get()
                                                        _stmt_stack[-1].append(value_78)
                                                        if value_78 is None:
                                                            raise PortableFault(1, None)
                                                        value_79 = value_78.get()
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = (value_79._fields[4].get() if value_79._addressed & (1 << 4) else value_79._fields[4])
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = local_t2p_l21962_98cff1ca34_20.get()
                                                        _stmt_stack[-1].append(value_82)
                                                        if value_82 is None:
                                                            raise PortableFault(1, None)
                                                        value_83 = value_82.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                                                        value_85 = _Cell(value_84)
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_63, value_67, value_73, value_77, value_81, value_85)
                                        value_27()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_87 = local_t2p_l21961_2e965d71bd_5
                                value_88 = value_87 + 1.0
                                local_t2p_l21961_2e965d71bd_5 = value_88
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
def fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, local_t2p_l21963_69a829496e_0, local_t2p_l21964_d214469de3_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc = True
    with state._heap.frame(state, (local_t2p_l21963_69a829496e_0, local_t2p_l21964_d214469de3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21964_d214469de3_1.get()
                value_4 = local_t2p_l21963_69a829496e_0.get()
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
                        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_10)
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
                value_12 = local_t2p_l21963_69a829496e_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = local_t2p_l21964_d214469de3_1.get()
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
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _roots.operands[0].append(value_18)
                return value_18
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
def fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, local_t2p_l21965_21cdbe81eb_0, local_t2p_l21966_c7e179a96c_1) -> str:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97 = True
    with state._heap.frame(state, (local_t2p_l21965_21cdbe81eb_0, local_t2p_l21966_c7e179a96c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21965_21cdbe81eb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                if value_5:
                    try:
                        value_6 = local_t2p_l21965_21cdbe81eb_0.get()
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
                value_8 = local_t2p_l21966_c7e179a96c_1.get()
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l21965_21cdbe81eb_0.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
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
                value_13 = local_t2p_l21965_21cdbe81eb_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 == 0
                if value_15:
                    value_16 = "undefined"
                else:
                    value_17 = local_t2p_l21965_21cdbe81eb_0.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                    value_19 = value_18 == 1
                    if value_19:
                        value_20 = "null"
                    else:
                        value_20 = ""
                    value_16 = value_20
                local_t2p_l21967_b7620710a7_20 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l21967_b7620710a7_20
                value_23 = "Error processing argument at index 0, conversion failure from " + value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_24)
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
    global _linked_fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fb242695fc4b
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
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
                local_t2p_l21968_d0f58af168_1 = value_1
                _roots.scopes[-1].append(local_t2p_l21968_d0f58af168_1)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21968_d0f58af168_1
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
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
                local_t2p_l21969_601ce9e13b_12 = value_12
                _roots.scopes[-1].append(local_t2p_l21969_601ce9e13b_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("NativeEventEmitter.prototype.constructor")
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_15()
                    return _Function(fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb, invoke, clone, state._function_code(fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_14, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l21970_51b0929324_18 = value_18
                _roots.scopes[-1].append(local_t2p_l21970_51b0929324_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l21969_601ce9e13b_12
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("constructor")
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l21970_51b0929324_18
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_22, value_23, value_26, value_27, value_28, value_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l21970_51b0929324_18
                value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                value_33 = value_32 == 7
                if value_33:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l21971_357c82ef6a_33 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_35 = local_t2p_l21971_357c82ef6a_33
                                    value_36 = local_t2p_l21970_51b0929324_18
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
                                    value_41 = len(value_40.cells)
                                    value_42 = int(value_41) & ((1 << 64) - 1)
                                    value_43 = float(value_42)
                                    value_44 = value_35 < value_43
                                    value_45 = value_44
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_45:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_46 = local_t2p_l21970_51b0929324_18
                                            if value_46.tag != 7:
                                                raise PortableFault(1, None)
                                            value_47 = value_46._read(0)
                                            if value_47 is None:
                                                raise PortableFault(1, None)
                                            value_48 = value_47.get()
                                            value_49 = (value_48._fields[3].get() if value_48._addressed & (1 << 3) else value_48._fields[3])
                                            if value_49 is None:
                                                raise PortableFault(1, None)
                                            value_50 = value_49.get()
                                            value_51 = local_t2p_l21971_357c82ef6a_33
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
                                            local_t2p_l21972_de8fec4788_54 = _roots.bind(_Cell(value_54))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_56 = local_t2p_l21972_de8fec4788_54.get()
                                            if value_56 is None:
                                                raise PortableFault(1, None)
                                            value_57 = value_56.get()
                                            value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                                            value_59 = _storage._copy_722c8d56560652(value_58, False)
                                            local_t2p_l21973_8a23dcf075_59 = value_59
                                            _roots.scopes[-1].append(local_t2p_l21973_8a23dcf075_59)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_61 = local_t2p_l21973_8a23dcf075_59
                                            value_62 = _storage._read_tag_722c8d56560652(value_61, _roots.operands[-1])
                                            value_63 = value_62 == 4
                                            value_64 = value_63
                                            if value_63:
                                                value_65 = local_t2p_l21973_8a23dcf075_59
                                                if value_65.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_66 = value_65._read(0)
                                                value_67 = value_66 == "prototype"
                                                value_64 = value_67
                                            if value_64:
                                                def value_68():
                                                    nonlocal local_t2p_l21971_357c82ef6a_33
                                                    try:
                                                        value_69 = None
                                                        try:
                                                            value_71 = local_t2p_l21972_de8fec4788_54.get()
                                                            if value_71 is None:
                                                                raise PortableFault(1, None)
                                                            value_72 = value_71.get()
                                                            value_70 = value_72
                                                        except PortableFault as value_73:
                                                            value_69 = value_73
                                                            value_70 = None
                                                        if value_69 is not None:
                                                            raise value_69
                                                        value_70._cell(8).value = "native EventEmitter constructor prototype needs its native template protocol"
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_68()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_74 = local_t2p_l21971_357c82ef6a_33
                                        value_75 = value_74 + 1.0
                                        local_t2p_l21971_357c82ef6a_33 = value_75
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
                        value_76 = local_t2p_l21968_d0f58af168_1
                        value_77 = local_t2p_l21969_601ce9e13b_12
                        value_78 = _storage._copy_722c8d56560652(value_77, False)
                        value_79 = Type_t2p_rt_electron_native_values_ts_JsElect_70c04487e2(value_76, value_78)
                        local_t2p_l21974_9dff4b41ba_79 = _roots.bind(_Cell(value_79))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = _roots.keep(local_t2p_l21974_9dff4b41ba_79)
                    value_82 = value_81
                _roots.operands[0].append(value_82)
                return value_82
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95(state, local_t2p_l21975_3ca4b62591_0, local_t2p_l21976_a4bf59f0c6_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95 = True
    with state._heap.frame(state, (local_t2p_l21975_3ca4b62591_0, local_t2p_l21976_a4bf59f0c6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21975_3ca4b62591_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l21975_3ca4b62591_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
                    try:
                        value_10 = local_t2p_l21976_a4bf59f0c6_1.get()
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _roots.operands[0].append(value_11)
                        return value_11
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
                value_12 = local_t2p_l21975_3ca4b62591_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                value_14 = value_13 == 7
                if value_14:
                    try:
                        value_15 = local_t2p_l21975_3ca4b62591_0.get()
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _roots.operands[0].append(value_16)
                        return value_16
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
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = local_t2p_l21975_3ca4b62591_0.get()
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        value_23 = _Cell(value_22)
                        value_24 = _Vector([value_23], 1)
                        local_t2p_l21977_9555f44d2b_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l21977_9555f44d2b_24)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_18, value_20, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282(state, local_t2p_l21978_3a39540b73_0, local_t2p_l21979_1cc5bbc337_1, local_t2p_l21980_51cfabbca2_2, local_t2p_l21981_d272105370_3, local_t2p_l21982_4bc7f9dcc9_4):
    "Generated function: fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282"
    with state._heap.frame(state, (local_t2p_l21978_3a39540b73_0, local_t2p_l21979_1cc5bbc337_1, local_t2p_l21980_51cfabbca2_2, local_t2p_l21981_d272105370_3, local_t2p_l21982_4bc7f9dcc9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l21978_3a39540b73_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l21981_d272105370_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21982_4bc7f9dcc9_4.get()
                _stmt_stack[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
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

_linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb = False
def fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb(state, local_t2p_l21983_5f3ed005cf_0, local_t2p_l21984_a9ef212be4_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb"
    global _linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb = True
    with state._heap.frame(state, (local_t2p_l21983_5f3ed005cf_0, local_t2p_l21984_a9ef212be4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: native EventEmitter constructor allocation needs its native template protocol")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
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
