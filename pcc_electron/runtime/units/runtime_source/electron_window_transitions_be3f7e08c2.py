# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_window_transitions_ts_Js_0452f77285(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663737363936653634366637373566373437323631366537333639373436393666366537333566373437335f7334613733353736393665363436663737353437323631366537333639373436393666366534383666373337343566333633323331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_read_3316348dba(self):
        return self._cell(1)

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(2)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(3)

class Type_t2p_rt_electron_window_transitions_ts_Pe_58b440b3ad(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663737363936653634366637373566373437323631366537333639373436393666366537333566373437335f7335303635363537323566333833393336"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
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

class Type_t2p_rt_electron_window_transitions_ts_Re_2748e882fb(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663737363936653634366637373566373437323631366537333639373436393666366537333566373437335f73353236353631366336643566333933363334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(0)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(1)

    @property
    def _slot_emitter_886f7a3925(self):
        return self._cell(2)

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(3)

    @property
    def _slot_base_cae662172f(self):
        return self._cell(4)

    @property
    def _slot_peers_722c57af20(self):
        return self._cell(5)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(6)

class Type_t2p_rt_electron_window_transitions_ts_Js_246302e526(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663737363936653634366637373566373437323631366537333639373436393666366537333566373437335f7334613733353736393665363436663737353437323631366537333639373436393666366534323639366536343639366536373566333733383330"
    __slots__ = ()
Type_t2p_rt_electron_window_transitions_ts_Js_246302e526._empty_0 = Type_t2p_rt_electron_window_transitions_ts_Js_246302e526(0, ())

class Type_t2p_rt_electron_window_transitions_ts_Js_aa3ad9e07a(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663737363936653634366637373566373437323631366537333639373436393666366537333566373437335f73346137333537363936653634366637373534373236313665373336393734363936663665373335663331333133333330"
    __slots__ = ()
Type_t2p_rt_electron_window_transitions_ts_Js_aa3ad9e07a._empty_0 = Type_t2p_rt_electron_window_transitions_ts_Js_aa3ad9e07a(0, ())

def fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b(state):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("webContents", "destroy", "show", "loadFile", "isDestroyed", "isFullScreen", "setFullScreen", "_events", "_eventsCount", "_maxListeners", "_browserViews", "once", "on", "off", "removeListener", "addListener", "rawListeners", "listeners", "listenerCount", "getMaxListeners", "emit", "then",)]
                        value_2 = _Vector(value_1, 22)
                        local_t2p_l22380_50c477e123_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l22380_50c477e123_2)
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

_linked_fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98 = False
def fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98(state, local_t2p_l22381_d28145e4ae_0, local_t2p_l22382_737fda1019_1, local_t2p_l22383_b956bd9a41_2, local_t2p_l22384_8ac79923a8_3):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98, unit_7b3fe7ddb961, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98 = True
    with state._heap.frame(state, (local_t2p_l22381_d28145e4ae_0, local_t2p_l22382_737fda1019_1, local_t2p_l22383_b956bd9a41_2, local_t2p_l22384_8ac79923a8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l22382_737fda1019_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l22383_b956bd9a41_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l22384_8ac79923a8_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_7, value_9, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l22385_aa2ff04b6c_13 = value_13
                _roots.scopes[-1].append(local_t2p_l22385_aa2ff04b6c_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l22385_aa2ff04b6c_13
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = local_t2p_l22381_d28145e4ae_0.get()
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                        value_24 = _Cell(value_23)
                        value_25 = local_t2p_l22381_d28145e4ae_0.get()
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                        value_31 = _Cell(value_30)
                        value_32 = local_t2p_l22381_d28145e4ae_0.get()
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        value_38 = _Cell(value_37)
                        value_39 = _Vector([value_24, value_31, value_38], 3)
                        local_t2p_l22386_12f899c677_39 = _roots.bind(_Cell(value_39))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l22386_12f899c677_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_17, value_43)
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

_linked_fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398 = False
def fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, local_t2p_l22387_be17b5bedf_0, local_t2p_l22388_7edf20daa9_1) -> float:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398 = True
    with state._heap.frame(state, (local_t2p_l22387_be17b5bedf_0, local_t2p_l22388_7edf20daa9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22387_be17b5bedf_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
                if value_5:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l22389_5487e3b759_5 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_7 = local_t2p_l22389_5487e3b759_5
                                    value_8 = local_t2p_l22387_be17b5bedf_0.get()
                                    if value_8 is None:
                                        raise PortableFault(1, None)
                                    value_9 = value_8.get()
                                    value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                                    if value_10 is None:
                                        raise PortableFault(1, None)
                                    value_11 = value_10.get()
                                    value_12 = len(value_11.cells)
                                    value_13 = int(value_12) & ((1 << 64) - 1)
                                    value_14 = float(value_13)
                                    value_15 = value_7 < value_14
                                    value_16 = value_15
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_16:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_17 = local_t2p_l22388_7edf20daa9_1.get()
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l22387_be17b5bedf_0.get()
                                        _stmt_stack[-1].append(value_20)
                                        if value_20 is None:
                                            raise PortableFault(1, None)
                                        value_21 = value_20.get()
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                                        _stmt_stack[-1].append(value_22)
                                        if value_22 is None:
                                            raise PortableFault(1, None)
                                        value_23 = value_22.get()
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = local_t2p_l22389_5487e3b759_5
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
                                        _stmt_stack[-1].append(value_27)
                                        if value_27 is None:
                                            raise PortableFault(1, None)
                                        value_28 = value_27.get()
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_19, value_31)
                                        if value_32:
                                            def value_33():
                                                nonlocal local_t2p_l22389_5487e3b759_5
                                                with _roots.heap.statement_context:
                                                    value_34 = local_t2p_l22389_5487e3b759_5
                                                    return (value_34,)
                                            _forwarded = value_33()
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
                                        value_35 = local_t2p_l22389_5487e3b759_5
                                        value_36 = value_35 + 1.0
                                        local_t2p_l22389_5487e3b759_5 = value_36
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
                value_37 = -(1.0)
                return value_37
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

_linked_fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa = False
def fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa(state, local_t2p_l22390_335056a9ad_0, local_t2p_l22391_8da0e8f755_1):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa = True
    with state._heap.frame(state, (local_t2p_l22390_335056a9ad_0, local_t2p_l22391_8da0e8f755_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22391_8da0e8f755_1.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l22391_8da0e8f755_1.get()
                value_7 = "function " + value_6
                value_8 = value_7 + "() { [native code] }"
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l22391_8da0e8f755_1.get()
                value_11 = value_10 != "isDestroyed"
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l22390_335056a9ad_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l22391_8da0e8f755_1.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_4, value_5, value_9, value_12, value_13, value_24)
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

_linked_fn_t2p_rt_electron_window_transitions_ts_js_a09be47576 = False
def fn_t2p_rt_electron_window_transitions_ts_js_a09be47576(state, local_t2p_l22392_0992425459_0, local_t2p_l22393_1aa76b8890_1, local_t2p_l22394_c0fe53842d_2, local_t2p_l22395_c44de2bb43_3):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_a09be47576"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_a09be47576, unit_6ec0dbd18efc, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_a09be47576:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_a09be47576 = True
    with state._heap.frame(state, (local_t2p_l22392_0992425459_0, local_t2p_l22393_1aa76b8890_1, local_t2p_l22394_c0fe53842d_2, local_t2p_l22395_c44de2bb43_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l22392_0992425459_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_ac1bd270f35fe2(value_5, _roots.operands[-1])
                value_7 = value_6 == 0
                if value_7:
                    try:
                        value_8 = Type_t2p_rt_electron_window_transitions_ts_Js_aa3ad9e07a._empty_0
                        _roots.operands[0].append(value_8)
                        return value_8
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
                        value_9 = local_t2p_l22392_0992425459_0.get()
                        _stmt_stack[-1].append(value_9)
                        if value_9.tag != 1:
                            raise PortableFault(1, None)
                        value_10 = value_9._read(0)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l22393_1aa76b8890_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l22394_c0fe53842d_2.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l22395_c44de2bb43_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_14)
                        with _roots.heap.scope_context:
                            try:
                                value_15 = _Vector([], 0)
                                local_t2p_l22396_2986f222d2_15 = _roots.bind(_Cell(value_15))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_17 = _roots.keep(local_t2p_l22396_2986f222d2_15)
                            value_18 = value_17
                        value_19 = _roots.keep(Type_t2p_rt_electron_window_transitions_ts_Re_2748e882fb(value_10, value_11, value_12, value_13, value_14, value_18, True))
                        local_t2p_l22397_3ef4bfc4a7_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l22397_3ef4bfc4a7_19)
                    value_22 = value_21
                local_t2p_l22398_3e9effc05a_22 = value_22
                _roots.scopes[-1].append(local_t2p_l22398_3e9effc05a_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = None
                try:
                    value_26 = local_t2p_l22398_3e9effc05a_22
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _stmt_stack[-1].append(value_27)
                    value_25 = value_27
                except PortableFault as value_28:
                    value_24 = value_28
                    value_25 = None
                value_29 = local_t2p_l22398_3e9effc05a_22
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l22394_c0fe53842d_2.get()
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                _stmt_stack[-1].append(value_33)
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("BaseWindow.prototype")
                _stmt_stack[-1].append(value_36)
                value_37 = fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b(state)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98(state, value_30, value_35, value_36, value_38)
                _stmt_stack[-1].append(value_39)
                if value_24 is not None:
                    raise value_24
                value_25._cell(4).value = _storage._store_722c8d56560652(value_25._cell(4).value, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_40 = _Cell("isFullScreen")
                        value_41 = _Cell("setFullScreen")
                        value_42 = _Cell("isDestroyed")
                        value_43 = _Vector([value_40, value_41, value_42], 3)
                        local_t2p_l22399_13a1df7005_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l22399_13a1df7005_43)
                    value_46 = value_45
                local_t2p_l22400_5b0c1353d6_46 = value_46
                _roots.scopes[-1].append(local_t2p_l22400_5b0c1353d6_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l22401_2c9c23f92b_47 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_49 = local_t2p_l22401_2c9c23f92b_47
                            value_50 = local_t2p_l22400_5b0c1353d6_46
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
                            _stmt_stack.append([])
                            try:
                                value_57 = local_t2p_l22398_3e9effc05a_22
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = (value_58._fields[4].get() if value_58._addressed & (1 << 4) else value_58._fields[4])
                                _stmt_stack[-1].append(value_59)
                                value_60 = _storage._copy_722c8d56560652(value_59, False)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l22400_5b0c1353d6_46
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l22401_2c9c23f92b_47
                                value_65 = value_64
                                if math.isnan(value_65):
                                    value_65 = 0
                                elif math.isinf(value_65):
                                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                                else:
                                    value_65 = int(value_65)
                                value_66 = int(value_65) & ((1 << 64) - 1)
                                if value_66 < 0 or value_66 >= len(value_63.cells):
                                    raise PortableFault(1, None)
                                value_67 = value_63.cells[value_66].get()
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = local_t2p_l22398_3e9effc05a_22
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = local_t2p_l22400_5b0c1353d6_46
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = local_t2p_l22401_2c9c23f92b_47
                                value_74 = value_73
                                if math.isnan(value_74):
                                    value_74 = 0
                                elif math.isinf(value_74):
                                    value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                else:
                                    value_74 = int(value_74)
                                value_75 = int(value_74) & ((1 << 64) - 1)
                                if value_75 < 0 or value_75 >= len(value_72.cells):
                                    raise PortableFault(1, None)
                                value_76 = value_72.cells[value_75].get()
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa(state, value_70, value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(True)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(True)
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(True)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_61, value_68, value_79, value_80, value_81, value_82)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_84 = local_t2p_l22401_2c9c23f92b_47
                                value_85 = value_84 + 1.0
                                local_t2p_l22401_2c9c23f92b_47 = value_85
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
                value_86 = local_t2p_l22398_3e9effc05a_22
                value_87 = value_86
                value_88 = Type_t2p_rt_electron_window_transitions_ts_Js_aa3ad9e07a(1, (value_87,))
                _roots.operands[0].append(value_88)
                return value_88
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

_linked_fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec = False
def fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec(state, local_t2p_l22402_21cb1150c0_0):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec = True
    with state._heap.frame(state, (local_t2p_l22402_21cb1150c0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l22402_21cb1150c0_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_d3a5a68f08cd9b(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("BrowserWindow.prototype")
                        _stmt_stack[-1].append(value_9)
                        with _roots.heap.scope_context:
                            try:
                                value_10 = _Cell("constructor")
                                value_11 = _Cell("then")
                                value_12 = _Vector([value_10, value_11], 2)
                                local_t2p_l22403_8fa1e6af6f_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l22403_8fa1e6af6f_12)
                            value_15 = value_14
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_8, value_9, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
                    except (_Return, _Thrown) as _stmt_error:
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
                value_19 = fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b(state)
                _stmt_stack[-1].append(value_19)
                local_t2p_l22404_364bb2c807_19 = value_19
                _roots.scopes[-1].append(local_t2p_l22404_364bb2c807_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l22404_364bb2c807_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = value_22.capacity
                try:
                    value_22.cells.append(_Cell("constructor"))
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
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l22402_21cb1150c0_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25.tag != 1:
                    raise PortableFault(1, None)
                value_26 = value_25._read(0)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l22402_21cb1150c0_0.get()
                _stmt_stack[-1].append(value_28)
                if value_28.tag != 1:
                    raise PortableFault(1, None)
                value_29 = value_28._read(0)
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[4].get() if value_30._addressed & (1 << 4) else value_30._fields[4])
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("BrowserWindow.prototype")
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l22404_364bb2c807_19
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98(state, value_27, value_33, value_34, value_36)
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

_linked_fn_t2p_rt_electron_window_transitions_ts_js_24bb544553 = False
def fn_t2p_rt_electron_window_transitions_ts_js_24bb544553(state, local_t2p_l22405_37cdc55bc5_0, local_t2p_l22406_76378a4fca_1):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_24bb544553"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_24bb544553, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_24bb544553:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_24bb544553 = True
    with state._heap.frame(state, (local_t2p_l22405_37cdc55bc5_0, local_t2p_l22406_76378a4fca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22406_76378a4fca_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: BrowserWindow requires an allocated receiver")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_6)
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
                value_8 = local_t2p_l22406_76378a4fca_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l22407_406c59b1fc_11 = value_11
                _roots.scopes[-1].append(local_t2p_l22407_406c59b1fc_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l22405_37cdc55bc5_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._read_tag_d3a5a68f08cd9b(value_13, _roots.operands[-1])
                value_15 = value_14 == 0
                if value_15:
                    with _roots.heap.scope_context:
                        try:
                            value_17 = [_Cell(item) for item in ("webContents", "once", "loadFile", "show", "destroy", "isDestroyed", "then",)]
                            value_18 = _Vector(value_17, 7)
                            local_t2p_l22408_2b40f3fbd8_18 = _roots.bind(_Cell(value_18))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_20 = _roots.keep(local_t2p_l22408_2b40f3fbd8_18)
                        value_21 = value_20
                    value_16 = value_21
                else:
                    value_22 = fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b(state)
                    _stmt_stack[-1].append(value_22)
                    value_16 = value_22
                local_t2p_l22409_eb68909fc6_22 = value_16
                _roots.scopes[-1].append(local_t2p_l22409_eb68909fc6_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l22409_eb68909fc6_22
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = value_25.capacity
                try:
                    value_25.cells.append(_Cell("constructor"))
                    value_27 = len(value_25.cells)
                    value_25.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                    if value_25.capacity != value_26:
                        value_25.owner = object()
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
                value_28 = local_t2p_l22405_37cdc55bc5_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._read_tag_d3a5a68f08cd9b(value_28, _roots.operands[-1])
                value_30 = value_29 == 0
                if value_30:
                    value_32 = local_t2p_l22407_406c59b1fc_11
                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell("BrowserWindow")
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l22409_eb68909fc6_22
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(False)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_34, value_35, value_37, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_31 = value_39
                else:
                    value_40 = local_t2p_l22405_37cdc55bc5_0.get()
                    _stmt_stack[-1].append(value_40)
                    if value_40.tag != 1:
                        raise PortableFault(1, None)
                    value_41 = value_40._read(0)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l22407_406c59b1fc_11
                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = _Cell("BrowserWindow")
                    _stmt_stack[-1].append(value_46)
                    value_47 = local_t2p_l22409_eb68909fc6_22
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98(state, value_42, value_45, value_46, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_31 = value_49
                local_t2p_l22410_c01f11e6c5_49 = value_31
                _roots.scopes[-1].append(local_t2p_l22410_c01f11e6c5_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l22410_c01f11e6c5_49
                value_52 = _storage._read_tag_722c8d56560652(value_51, _roots.operands[-1])
                value_53 = value_52 == 7
                if value_53:
                    try:
                        value_54 = None
                        try:
                            value_56 = local_t2p_l22406_76378a4fca_1.get()
                            if value_56.tag != 7:
                                raise PortableFault(1, None)
                            value_57 = value_56._read(0)
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57.get()
                            value_55 = value_58
                        except PortableFault as value_59:
                            value_54 = value_59
                            value_55 = None
                        value_60 = local_t2p_l22410_c01f11e6c5_49
                        if value_60.tag != 7:
                            raise PortableFault(1, None)
                        value_61 = value_60._read(0)
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        value_63 = (value_62._fields[6].get() if value_62._addressed & (1 << 6) else value_62._fields[6])
                        value_64 = _storage._copy_bd2038ed2e069f(value_63, False)
                        if value_54 is not None:
                            raise value_54
                        value_55._cell(6).value = _storage._store_bd2038ed2e069f(value_55._cell(6).value, value_64)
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
                value_65 = local_t2p_l22406_76378a4fca_1.get()
                value_66 = _storage._copy_722c8d56560652(value_65, False)
                _roots.operands[0].append(value_66)
                return value_66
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

_linked_fn_t2p_rt_electron_window_transitions_ts_js_17bb124003 = False
def fn_t2p_rt_electron_window_transitions_ts_js_17bb124003(state, local_t2p_l22411_c5b37c3f33_0, local_t2p_l22412_f79c430684_1, local_t2p_l22413_22f861f9d6_2, local_t2p_l22414_ff89459c64_3) -> None:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_17bb124003"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_17bb124003, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_17bb124003:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_17bb124003 = True
    with state._heap.frame(state, (local_t2p_l22411_c5b37c3f33_0, local_t2p_l22412_f79c430684_1, local_t2p_l22413_22f861f9d6_2, local_t2p_l22414_ff89459c64_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l22411_c5b37c3f33_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_d3a5a68f08cd9b(value_5, _roots.operands[-1])
                value_7 = value_6 == 0
                if value_7:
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
                value_8 = local_t2p_l22411_c5b37c3f33_0.get()
                if value_8.tag != 1:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                local_t2p_l22415_af7fbf0426_9 = value_9
                _roots.scopes[-1].append(local_t2p_l22415_af7fbf0426_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l22415_af7fbf0426_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
                value_14 = not (value_13)
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l22415_af7fbf0426_9
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l22412_f79c430684_1.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_17, value_20)
                    value_22 = value_21 >= 0.0
                    value_15 = value_22
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("t2p: window transition owner cannot attach this window")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_23)
                        _stmt_stack[-1].append(value_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l22415_af7fbf0426_9
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    try:
                        value_29 = local_t2p_l22412_f79c430684_1.get()
                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                        value_31 = local_t2p_l22413_22f861f9d6_2.get()
                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                        value_33 = local_t2p_l22414_ff89459c64_3.get()
                        value_34 = Type_t2p_rt_electron_window_transitions_ts_Pe_58b440b3ad(value_30, value_32, value_33)
                        local_t2p_l22416_52ea56665f_34 = _roots.bind(_Cell(value_34))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l22416_52ea56665f_34)
                    value_37 = value_36
                value_38 = value_28.capacity
                try:
                    value_28.cells.append(_Cell(value_37))
                    value_39 = len(value_28.cells)
                    value_28.capacity = value_38 if value_39 <= value_38 else max(value_39, max(1, value_38 * 2))
                    if value_28.capacity != value_38:
                        value_28.owner = object()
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
                with _roots.heap.scope_context:
                    try:
                        value_40 = [_Cell(item) for item in ("blur", "focus", "close", "show", "hide", "minimize", "maximize", "restore",)]
                        value_41 = _Vector(value_40, 8)
                        local_t2p_l22417_3c7b435d77_41 = _roots.bind(_Cell(value_41))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l22417_3c7b435d77_41)
                    value_44 = value_43
                local_t2p_l22418_324212edcd_44 = value_44
                _roots.scopes[-1].append(local_t2p_l22418_324212edcd_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("BrowserWindow native listener table")
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    try:
                        value_49 = [_Cell(item) for item in ("blur", "focus", "close", "show", "hide", "minimize", "maximize", "restore", "closed", "enter-full-screen", "leave-full-screen", "newListener", "removeListener", "error",)]
                        value_50 = _Vector(value_49, 14)
                        local_t2p_l22419_bf28356923_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l22419_bf28356923_50)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(False)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_47, value_48, value_54, value_55)
                _stmt_stack[-1].append(value_56)
                local_t2p_l22420_658d57b1e6_56 = value_56
                _roots.scopes[-1].append(local_t2p_l22420_658d57b1e6_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l22420_658d57b1e6_56
                value_59 = _storage._read_tag_722c8d56560652(value_58, _roots.operands[-1])
                value_60 = value_59 != 7
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_61 = _Cell("t2p: native window listener table needs object storage")
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_61)
                        _stmt_stack[-1].append(value_62)
                    except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l22421_67e3d92b85_62 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_64 = local_t2p_l22421_67e3d92b85_62
                            value_65 = local_t2p_l22418_324212edcd_44
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            value_67 = len(value_66.cells)
                            value_68 = int(value_67) & ((1 << 64) - 1)
                            value_69 = float(value_68)
                            value_70 = value_64 < value_69
                            value_71 = value_70
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_71:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l22420_658d57b1e6_56
                                if value_72.tag != 7:
                                    raise PortableFault(1, None)
                                value_73 = value_72._read(0)
                                _stmt_stack[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
                                _stmt_stack[-1].append(value_75)
                                if value_75 is None:
                                    raise PortableFault(1, None)
                                value_76 = value_75.get()
                                _stmt_stack[-1].append(value_76)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_77 = local_t2p_l22418_324212edcd_44
                                        if value_77 is None:
                                            raise PortableFault(1, None)
                                        value_78 = value_77.get()
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = local_t2p_l22421_67e3d92b85_62
                                        value_80 = value_79
                                        if math.isnan(value_80):
                                            value_80 = 0
                                        elif math.isinf(value_80):
                                            value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                        else:
                                            value_80 = int(value_80)
                                        value_81 = int(value_80) & ((1 << 64) - 1)
                                        if value_81 < 0 or value_81 >= len(value_78.cells):
                                            raise PortableFault(1, None)
                                        value_82 = value_78.cells[value_81].get()
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = local_t2p_l22418_324212edcd_44
                                        if value_88 is None:
                                            raise PortableFault(1, None)
                                        value_89 = value_88.get()
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = local_t2p_l22421_67e3d92b85_62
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
                                        value_94 = "BrowserWindow internal " + value_93
                                        value_95 = value_94 + " listeners need their native source"
                                        value_96 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_84, value_85, value_86, value_87, False, True, True, True, value_95))
                                        local_t2p_l22422_597e9f7c6f_96 = _roots.bind(_Cell(value_96))
                                    value_98 = _roots.keep(local_t2p_l22422_597e9f7c6f_96)
                                    value_99 = value_98
                                value_100 = value_76.capacity
                                try:
                                    value_76.cells.append(_Cell(value_99))
                                    value_101 = len(value_76.cells)
                                    value_76.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                                    if value_76.capacity != value_100:
                                        value_76.owner = object()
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
                                value_102 = local_t2p_l22421_67e3d92b85_62
                                value_103 = value_102 + 1.0
                                local_t2p_l22421_67e3d92b85_62 = value_103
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
                value_104 = _Cell("")
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(0.0)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("()=>{this._browserViews.forEach(e=>e.webContents?.close({waitForBeforeUnload:!0}))}")
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(False)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(True)
                _stmt_stack[-1].append(value_108)
                value_109 = local_t2p_l22412_f79c430684_1.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _storage._copy_722c8d56560652(value_109, False)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                def value_112(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_113 = capture0.get()
                        value_114 = _storage._copy_722c8d56560652(value_113, True)
                        value_115 = _Cell(value_114)
                        return value_112(value_115)
                    return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911), (state, capture0,))
                value_116 = _roots.keep(value_112(value_111))
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_104, value_105, value_106, value_107, value_108, value_117)
                _stmt_stack[-1].append(value_118)
                local_t2p_l22423_3b2754a220_118 = value_118
                _roots.scopes[-1].append(local_t2p_l22423_3b2754a220_118)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l22420_658d57b1e6_56
                value_121 = _storage._copy_722c8d56560652(value_120, False)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("closed")
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l22423_3b2754a220_118
                value_125 = _storage._copy_722c8d56560652(value_124, False)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_122, value_123, value_126)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_128 = local_t2p_l22412_f79c430684_1.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _storage._copy_722c8d56560652(value_128, False)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell("_events")
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l22420_658d57b1e6_56
                value_133 = _storage._copy_722c8d56560652(value_132, False)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_130, value_131, value_134)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_136 = local_t2p_l22412_f79c430684_1.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _storage._copy_722c8d56560652(value_136, False)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("_eventsCount")
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(9.0)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_138, value_139, value_142)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_144 = local_t2p_l22412_f79c430684_1.get()
                _stmt_stack[-1].append(value_144)
                value_145 = _storage._copy_722c8d56560652(value_144, False)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("_browserViews")
                _stmt_stack[-1].append(value_147)
                with _roots.heap.scope_context:
                    try:
                        value_148 = _Vector([], 0)
                        local_t2p_l22424_56a92200be_148 = _roots.bind(_Cell(value_148))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_150 = _roots.keep(local_t2p_l22424_56a92200be_148)
                    value_151 = value_150
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_146, value_147, value_154)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269 = False
def fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269(state, local_t2p_l22425_a26cb39211_0, local_t2p_l22426_8460d02140_1, local_t2p_l22427_d24f105867_2) -> None:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269 = True
    with state._heap.frame(state, (local_t2p_l22425_a26cb39211_0, local_t2p_l22426_8460d02140_1, local_t2p_l22427_d24f105867_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l22425_a26cb39211_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_d3a5a68f08cd9b(value_4, _roots.operands[-1])
                value_6 = value_5 == 0
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: window events require their explicit transition owner")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
                        _stmt_stack[-1].append(value_8)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_9 = local_t2p_l22425_a26cb39211_0.get()
                if value_9.tag != 1:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                local_t2p_l22428_597be58bdf_10 = value_10
                _roots.scopes[-1].append(local_t2p_l22428_597be58bdf_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l22428_597be58bdf_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l22426_8460d02140_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_13, value_16)
                local_t2p_l22429_a290f1b165_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l22429_a290f1b165_17
                value_20 = value_19 < 0.0
                if value_20:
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
                value_21 = local_t2p_l22427_d24f105867_2.get()
                value_22 = value_21 != "closed"
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l22428_597be58bdf_10
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
                    _stmt_stack[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l22429_a290f1b165_17
                    value_29 = value_28
                    if math.isnan(value_29):
                        value_29 = 0
                    elif math.isinf(value_29):
                        value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                    else:
                        value_29 = int(value_29)
                    value_30 = int(value_29) & ((1 << 64) - 1)
                    if value_30 < 0 or value_30 >= len(value_27.cells):
                        raise PortableFault(1, None)
                    value_31 = value_27.cells[value_30].get()
                    _stmt_stack[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                    _stmt_stack[-1].append(value_33)
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.invoke()
                    value_35 = value_34
                    if not value_34:
                        value_36 = local_t2p_l22428_597be58bdf_10
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l22426_8460d02140_1.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_37, value_40)
                        value_42 = value_41 < 0.0
                        value_35 = value_42
                    value_23 = value_35
                if value_23:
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
                value_43 = local_t2p_l22428_597be58bdf_10
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                _stmt_stack[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _stmt_stack[-1].append(value_46)
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l22426_8460d02140_1.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _storage._copy_722c8d56560652(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l22427_d24f105867_2.get()
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l22428_597be58bdf_10
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502(state, capture0, capture1, capture2)
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _storage._copy_722c8d56560652(value_56, True)
                        value_58 = _Cell(value_57)
                        value_59 = capture1.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture2.get()
                        value_62 = _Cell(value_61)
                        return value_55(value_58, value_60, value_62)
                    return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502), (state, capture0, capture1, capture2,))
                value_63 = _roots.keep(value_55(value_50, value_52, value_54))
                if value_47 is None:
                    raise PortableFault(1, None)
                value_64 = value_47.invoke(value_63)
                _stmt_stack[-1].append(value_64)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_window_transitions_ts_js_e21e0aa7ae(state, local_t2p_l22430_56ba1edb95_0, local_t2p_l22431_74bb2d1630_1) -> None:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_e21e0aa7ae"
    with state._heap.frame(state, (local_t2p_l22430_56ba1edb95_0, local_t2p_l22431_74bb2d1630_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22430_56ba1edb95_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_d3a5a68f08cd9b(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                if value_5:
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
                value_6 = local_t2p_l22430_56ba1edb95_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6.tag != 1:
                    raise PortableFault(1, None)
                value_7 = value_6._read(0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l22431_74bb2d1630_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_8, value_11)
                local_t2p_l22432_2e68eb9429_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l22432_2e68eb9429_12
                value_15 = value_14 < 0.0
                if value_15:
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
                value_16 = local_t2p_l22430_56ba1edb95_0.get()
                if value_16.tag != 1:
                    raise PortableFault(1, None)
                value_17 = value_16._read(0)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                local_t2p_l22433_2d6c98fca9_19 = value_19
                _roots.scopes[-1].append(local_t2p_l22433_2d6c98fca9_19)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_21 = local_t2p_l22432_2e68eb9429_12
                    local_t2p_l22434_6f6dbbb0aa_21 = value_21
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l22434_6f6dbbb0aa_21
                            value_24 = value_23 + 1.0
                            value_25 = local_t2p_l22433_2d6c98fca9_19
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = len(value_26.cells)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_24 < value_29
                            value_31 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            try:
                                value_32 = None
                                try:
                                    value_34 = local_t2p_l22433_2d6c98fca9_19
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    value_33 = value_35
                                except PortableFault as value_36:
                                    value_32 = value_36
                                    value_33 = None
                                value_37 = local_t2p_l22434_6f6dbbb0aa_21
                                value_38 = value_37
                                if math.isnan(value_38):
                                    value_38 = 0
                                elif math.isinf(value_38):
                                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                else:
                                    value_38 = int(value_38)
                                value_39 = int(value_38) & ((1 << 64) - 1)
                                value_40 = local_t2p_l22433_2d6c98fca9_19
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                value_42 = local_t2p_l22434_6f6dbbb0aa_21
                                value_43 = value_42 + 1.0
                                value_44 = value_43
                                if math.isnan(value_44):
                                    value_44 = 0
                                elif math.isinf(value_44):
                                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                else:
                                    value_44 = int(value_44)
                                value_45 = int(value_44) & ((1 << 64) - 1)
                                if value_45 < 0 or value_45 >= len(value_41.cells):
                                    raise PortableFault(1, None)
                                value_46 = value_41.cells[value_45].get()
                                if value_32 is not None:
                                    raise value_32
                                if value_39 < 0 or value_39 >= len(value_33.cells):
                                    raise PortableFault(1, None)
                                value_33.cells[value_39].value = value_46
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
                                value_47 = local_t2p_l22434_6f6dbbb0aa_21
                                value_48 = value_47 + 1.0
                                local_t2p_l22434_6f6dbbb0aa_21 = value_48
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
                value_49 = local_t2p_l22433_2d6c98fca9_19
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = len(value_50.cells)
                value_52 = int(value_51) & ((1 << 64) - 1)
                value_53 = value_52 > 0
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l22433_2d6c98fca9_19
                        value_55 = local_t2p_l22433_2d6c98fca9_19
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = len(value_56.cells)
                        value_58 = int(value_57) & ((1 << 64) - 1)
                        value_59 = value_58 - 1
                        value_60 = int(value_59) & ((1 << 64) - 1)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_61 = value_54.get()
                        _stmt_stack[-1].append(value_61)
                        if value_60 < 0 or value_60 > len(value_61.cells):
                            raise PortableFault(1, None)
                        for value_62 in value_61.cells[value_60:]:
                            value_62.clear()
                        del value_61.cells[value_60:]
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_window_transitions_ts_js_ea18daa1e5(state, local_t2p_l22435_439df4a7cd_0):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_ea18daa1e5"
    with state._heap.frame(state, (local_t2p_l22435_439df4a7cd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l22435_439df4a7cd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_d3a5a68f08cd9b(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                if value_4:
                    _stmt_stack.append([])
                    try:
                        def value_5():
                            def invoke():
                                return fn_t2p_rt_electron_window_transitions_ts_t2_b871190956(state)
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_b871190956, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_b871190956), (state, ))
                        value_6 = _roots.keep(value_5())
                        _roots.operands[0].append(value_6)
                        return value_6
                    except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l22435_439df4a7cd_0.get()
                if value_7.tag != 1:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                local_t2p_l22436_082ae3c9e5_8 = value_8
                _roots.scopes[-1].append(local_t2p_l22436_082ae3c9e5_8)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = None
                try:
                    value_12 = local_t2p_l22436_082ae3c9e5_8
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                if value_10 is not None:
                    raise value_10
                value_11._cell(6).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = None
                try:
                    value_17 = local_t2p_l22436_082ae3c9e5_8
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                with _roots.heap.scope_context:
                    try:
                        value_20 = _Vector([], 0)
                        local_t2p_l22437_7311c32208_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l22437_7311c32208_20)
                    value_23 = value_22
                if value_15 is not None:
                    raise value_15
                value_16._cell(5).value = value_23
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l22436_082ae3c9e5_8
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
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

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2(state, local_t2p_l22438_8aa28ff3ed_0, local_t2p_l22439_da57961c86_1, local_t2p_l22440_235c59fecd_2, local_t2p_l22441_2c85929d20_3, local_t2p_l22442_a762ac1c76_4, local_t2p_l22443_80207c73d6_5):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2 = True
    with state._heap.frame(state, (local_t2p_l22438_8aa28ff3ed_0, local_t2p_l22439_da57961c86_1, local_t2p_l22440_235c59fecd_2, local_t2p_l22441_2c85929d20_3, local_t2p_l22442_a762ac1c76_4, local_t2p_l22443_80207c73d6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l22439_da57961c86_1.get()
                value_8 = value_7 == "setFullScreen"
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l22443_80207c73d6_5.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = len(value_11.cells)
                    value_13 = int(value_12) & ((1 << 64) - 1)
                    value_14 = float(value_13)
                    value_15 = value_14 == 0.0
                    value_9 = value_15
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Insufficient number of arguments.")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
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
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l22438_8aa28ff3ed_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l22442_a762ac1c76_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_19, value_22)
                local_t2p_l22444_9d7e1abf87_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l22444_9d7e1abf87_23
                value_26 = value_25 < 0.0
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l22439_da57961c86_1.get()
                        value_28 = value_27 == "isDestroyed"
                        if value_28:
                            value_30 = _Cell(True)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_29 = value_31
                        else:
                            value_32 = _Cell("Object has been destroyed")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_29 = value_33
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
                value_34 = local_t2p_l22438_8aa28ff3ed_0.get()
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = (value_35._fields[5].get() if value_35._addressed & (1 << 5) else value_35._fields[5])
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                value_38 = local_t2p_l22444_9d7e1abf87_23
                value_39 = value_38
                if math.isnan(value_39):
                    value_39 = 0
                elif math.isinf(value_39):
                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                else:
                    value_39 = int(value_39)
                value_40 = int(value_39) & ((1 << 64) - 1)
                if value_40 < 0 or value_40 >= len(value_37.cells):
                    raise PortableFault(1, None)
                value_41 = value_37.cells[value_40].get()
                local_t2p_l22445_8c2136b698_41 = value_41
                _roots.scopes[-1].append(local_t2p_l22445_8c2136b698_41)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l22445_8c2136b698_41
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                _stmt_stack[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.invoke()
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l22438_8aa28ff3ed_0.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = local_t2p_l22442_a762ac1c76_4.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = _storage._copy_722c8d56560652(value_50, False)
                    _stmt_stack[-1].append(value_51)
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_49, value_52)
                    value_54 = value_53 < 0.0
                    value_47 = value_54
                local_t2p_l22446_284aec9bec_54 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l22439_da57961c86_1.get()
                value_57 = value_56 == "isDestroyed"
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l22446_284aec9bec_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_59)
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
                value_61 = local_t2p_l22446_284aec9bec_54
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_62 = _Cell("Object has been destroyed")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_62)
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
                value_64 = local_t2p_l22445_8c2136b698_41
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                value_67 = _storage._copy_722c8d56560652(value_66, False)
                local_t2p_l22447_0a3eb72fb4_67 = value_67
                _roots.scopes[-1].append(local_t2p_l22447_0a3eb72fb4_67)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l22439_da57961c86_1.get()
                value_70 = value_69 == "isFullScreen"
                if value_70:
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l22438_8aa28ff3ed_0.get()
                        _stmt_stack[-1].append(value_71)
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                        _stmt_stack[-1].append(value_73)
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l22447_0a3eb72fb4_67
                        value_77 = _storage._copy_722c8d56560652(value_76, False)
                        _stmt_stack[-1].append(value_77)
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_78 = value_75.invoke(value_77)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_79)
                        _stmt_stack[-1].append(value_80)
                        _roots.operands[0].append(value_80)
                        return value_80
                    except (_Return, _Thrown) as _stmt_error:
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
                value_81 = local_t2p_l22438_8aa28ff3ed_0.get()
                _stmt_stack[-1].append(value_81)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _stmt_stack[-1].append(value_82)
                value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
                _stmt_stack[-1].append(value_83)
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                _stmt_stack[-1].append(value_84)
                value_85 = (value_84._fields[2].get() if value_84._addressed & (1 << 2) else value_84._fields[2])
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l22447_0a3eb72fb4_67
                value_87 = _storage._copy_722c8d56560652(value_86, False)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l22443_80207c73d6_5.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(0.0)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_89, value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_92)
                if value_85 is None:
                    raise PortableFault(1, None)
                value_94 = value_85.invoke(value_87, value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_95)
                _roots.operands[0].append(value_95)
                return value_95
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9(state, local_t2p_l22448_46b5b64b22_0, local_t2p_l22449_651b02f8cb_1, local_t2p_l22450_58173878cf_2, local_t2p_l22451_5e5e1058c7_3):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9 = True
    with state._heap.frame(state, (local_t2p_l22448_46b5b64b22_0, local_t2p_l22449_651b02f8cb_1, local_t2p_l22450_58173878cf_2, local_t2p_l22451_5e5e1058c7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l22451_5e5e1058c7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("webContents")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l22452_c0572565aa_11 = value_11
                _roots.scopes[-1].append(local_t2p_l22452_c0572565aa_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l22452_c0572565aa_11
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 == 1
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l22452_c0572565aa_11
                    value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                    value_19 = value_18 == 0
                    value_16 = value_19
                if value_16:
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
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_21)
                local_t2p_l22453_4afedf3686_21 = value_21
                _roots.scopes[-1].append(local_t2p_l22453_4afedf3686_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l22453_4afedf3686_21
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("waitForBeforeUnload")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_25, value_26, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l22452_c0572565aa_11
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("close")
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    try:
                        value_35 = local_t2p_l22453_4afedf3686_21
                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                        value_37 = _Cell(value_36)
                        value_38 = _Vector([value_37], 1)
                        local_t2p_l22454_6b85c9dcbe_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l22454_6b85c9dcbe_38)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_33, value_34, value_42)
                _stmt_stack[-1].append(value_43)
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

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911(state, local_t2p_l22455_addbfee967_0, local_t2p_l22456_bc837c5c09_1, local_t2p_l22457_ead8d7ae72_2, local_t2p_l22458_e355cccad8_3, local_t2p_l22459_923287db3b_4):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911 = True
    with state._heap.frame(state, (local_t2p_l22455_addbfee967_0, local_t2p_l22456_bc837c5c09_1, local_t2p_l22457_ead8d7ae72_2, local_t2p_l22458_e355cccad8_3, local_t2p_l22459_923287db3b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("e=>e.webContents?.close({waitForBeforeUnload:!0})")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_6, value_7, value_8, value_9, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l22460_1e94084a83_14 = value_14
                _roots.scopes[-1].append(local_t2p_l22460_1e94084a83_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l22455_addbfee967_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("_browserViews")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("forEach")
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        value_23 = local_t2p_l22460_1e94084a83_14
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        value_25 = _Cell(value_24)
                        value_26 = _Vector([value_25], 1)
                        local_t2p_l22461_785ed3ff3c_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l22461_785ed3ff3c_26)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_21, value_22, value_30)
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
            _stmt_stack.append([])
            try:
                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103(state, local_t2p_l22462_39bb9489a3_0, local_t2p_l22463_2eb634d92f_1):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103, unit_8214ab73f18b, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103:
        from pcc_electron.runtime.units.runtime_source import electron_event_1eb9ab9214 as unit_8214ab73f18b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103 = True
    with state._heap.frame(state, (local_t2p_l22462_39bb9489a3_0, local_t2p_l22463_2eb634d92f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l22462_39bb9489a3_0.get()
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = local_t2p_l22463_2eb634d92f_1.get()
                        _stmt_stack[-1].append(value_7)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _roots.keep(_Vector([value_6, value_12], 2))
                        local_t2p_l22464_5891ada654_13 = _roots.bind(_Cell(value_13))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l22464_5891ada654_13)
                    value_16 = value_15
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

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502(state, local_t2p_l22465_049657ab47_0, local_t2p_l22466_57dafa30a2_1, local_t2p_l22467_93bfecd611_2):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502, unit_9255054cf04b
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502 = True
    with state._heap.frame(state, (local_t2p_l22465_049657ab47_0, local_t2p_l22466_57dafa30a2_1, local_t2p_l22467_93bfecd611_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l22465_049657ab47_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("emit")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l22466_57dafa30a2_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l22467_93bfecd611_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103(state, capture0, capture1)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        value_15 = capture1.get()
                        value_16 = _Cell(value_15)
                        return value_12(value_14, value_16)
                    return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103), (state, capture0, capture1,))
                value_17 = _roots.keep(value_12(value_9, value_11))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("BrowserWindow.emit")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_6, value_7, value_18, value_19)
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

def fn_t2p_rt_electron_window_transitions_ts_t2_b871190956(state) -> None:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_b871190956"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
