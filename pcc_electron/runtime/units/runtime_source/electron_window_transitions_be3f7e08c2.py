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
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("webContents", "destroy", "show", "loadFile", "isDestroyed", "isFullScreen", "setFullScreen", "_events", "_eventsCount", "_maxListeners", "_browserViews", "once", "on", "off", "removeListener", "addListener", "rawListeners", "listeners", "listenerCount", "getMaxListeners", "emit", "then",)]
                        value_2 = _Vector(value_1, 22)
                        local_t2p_l11369_90239776b2_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l11369_90239776b2_2)
                    value_5 = _roots.keep(value_4)
                _roots.operands[0].append(value_5)
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98 = False
def fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98(state, local_t2p_l11370_398f645a36_0, local_t2p_l11371_dfc84cd228_1, local_t2p_l11372_b9d7efbdad_2, local_t2p_l11373_d4734aff58_3):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98, unit_51fda80c043a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98 = True
    with state._heap.frame(state, (local_t2p_l11370_398f645a36_0, local_t2p_l11371_dfc84cd228_1, local_t2p_l11372_b9d7efbdad_2, local_t2p_l11373_d4734aff58_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l11371_dfc84cd228_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l11372_b9d7efbdad_2.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l11373_d4734aff58_3.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(False)
                _roots.operands[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_7, value_9, value_11, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l11374_67909fc4f1_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l11374_67909fc4f1_13.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = local_t2p_l11370_398f645a36_0.get()
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        value_24 = _Cell(value_23)
                        value_25 = local_t2p_l11370_398f645a36_0.get()
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        value_31 = _Cell(value_30)
                        value_32 = local_t2p_l11370_398f645a36_0.get()
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        value_38 = _Cell(value_37)
                        value_39 = _Vector([value_24, value_31, value_38], 3)
                        local_t2p_l11375_7315ffc132_39 = _roots.bind(_Cell(value_39))
                    finally:
                        _roots.heap.poll()
                    value_41 = _roots.keep(local_t2p_l11375_7315ffc132_39)
                    value_42 = _roots.keep(value_41)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_17, value_43)
                _roots.operands[-1].append(value_44)
                _roots.operands[0].append(value_44)
                return value_44
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398 = False
def fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, local_t2p_l11376_c19733a0c1_0, local_t2p_l11377_1513ee8d59_1) -> float:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398, unit_232313f05355
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398 = True
    with state._heap.frame(state, (local_t2p_l11376_c19733a0c1_0, local_t2p_l11377_1513ee8d59_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11376_c19733a0c1_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
                if value_5:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l11378_4d0ed9e092_5 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_7 = local_t2p_l11378_4d0ed9e092_5
                                    value_8 = local_t2p_l11376_c19733a0c1_0.get()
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
                                    _roots.heap.poll()
                                if not value_16:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_17 = local_t2p_l11377_1513ee8d59_1.get()
                                        _roots.operands[-1].append(value_17)
                                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                        _roots.operands[-1].append(value_18)
                                        value_19 = _Cell(value_18)
                                        _roots.operands[-1].append(value_19)
                                        value_20 = local_t2p_l11376_c19733a0c1_0.get()
                                        _roots.operands[-1].append(value_20)
                                        if value_20 is None:
                                            raise PortableFault(1, None)
                                        value_21 = value_20.get()
                                        _roots.operands[-1].append(value_21)
                                        value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                                        _roots.operands[-1].append(value_22)
                                        if value_22 is None:
                                            raise PortableFault(1, None)
                                        value_23 = value_22.get()
                                        _roots.operands[-1].append(value_23)
                                        value_24 = local_t2p_l11378_4d0ed9e092_5
                                        value_25 = _roots.keep(value_24)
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
                                        _roots.operands[-1].append(value_27)
                                        if value_27 is None:
                                            raise PortableFault(1, None)
                                        value_28 = value_27.get()
                                        _roots.operands[-1].append(value_28)
                                        value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                                        _roots.operands[-1].append(value_29)
                                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                        _roots.operands[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _roots.operands[-1].append(value_31)
                                        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_19, value_31)
                                        if value_32:
                                            def value_33():
                                                nonlocal local_t2p_l11378_4d0ed9e092_5
                                                with _roots.heap.statement_context:
                                                    value_34 = local_t2p_l11378_4d0ed9e092_5
                                                    raise _Return(value_34)
                                            value_33()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_35 = local_t2p_l11378_4d0ed9e092_5
                                        value_36 = value_35 + 1.0
                                        local_t2p_l11378_4d0ed9e092_5 = value_36
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            try:
                value_37 = -(1.0)
                return value_37
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa = False
def fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa(state, local_t2p_l11379_f56a723376_0, local_t2p_l11380_7d7c62858a_1):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa = True
    with state._heap.frame(state, (local_t2p_l11379_f56a723376_0, local_t2p_l11380_7d7c62858a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11380_7d7c62858a_1.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l11380_7d7c62858a_1.get()
                value_7 = "function " + value_6
                value_8 = value_7 + "() { [native code] }"
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l11380_7d7c62858a_1.get()
                value_11 = value_10 != "isDestroyed"
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(True)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l11379_f56a723376_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l11380_7d7c62858a_1.get()
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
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
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_4, value_5, value_9, value_12, value_13, value_24)
                _roots.operands[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_js_a09be47576 = False
def fn_t2p_rt_electron_window_transitions_ts_js_a09be47576(state, local_t2p_l11381_8ef4d430ab_0, local_t2p_l11382_4bf1fc7029_1, local_t2p_l11383_a7a42e55fc_2, local_t2p_l11384_d16bf0b082_3):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_a09be47576"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_a09be47576, unit_6ec0dbd18efc, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_a09be47576:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_a09be47576 = True
    with state._heap.frame(state, (local_t2p_l11381_8ef4d430ab_0, local_t2p_l11382_4bf1fc7029_1, local_t2p_l11383_a7a42e55fc_2, local_t2p_l11384_d16bf0b082_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l11381_8ef4d430ab_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._read_tag_ac1bd270f35fe2(value_5, _roots.operands[-1])
                value_7 = value_6 == 0
                if value_7:
                    try:
                        value_8 = Type_t2p_rt_electron_window_transitions_ts_Js_aa3ad9e07a._empty_0
                        _roots.operands[0].append(value_8)
                        return value_8
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l11381_8ef4d430ab_0.get()
                        _roots.operands[-1].append(value_9)
                        if value_9.tag != 1:
                            raise PortableFault(1, None)
                        value_10 = value_9._read(0)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l11382_4bf1fc7029_1.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l11383_a7a42e55fc_2.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l11384_d16bf0b082_3.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_14)
                        with _roots.heap.scope_context:
                            try:
                                value_15 = _Vector([], 0)
                                local_t2p_l11385_c6af957d06_15 = _roots.bind(_Cell(value_15))
                            finally:
                                _roots.heap.poll()
                            value_17 = _roots.keep(local_t2p_l11385_c6af957d06_15)
                            value_18 = _roots.keep(value_17)
                        value_19 = _roots.keep(Type_t2p_rt_electron_window_transitions_ts_Re_2748e882fb(value_10, value_11, value_12, value_13, value_14, value_18, True))
                        local_t2p_l11386_5d115dc215_19 = _roots.bind(_Cell(value_19))
                    value_21 = _roots.keep(local_t2p_l11386_5d115dc215_19)
                    value_22 = _roots.keep(value_21)
                local_t2p_l11387_d07fe387d8_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                value_24 = _roots.keep(None)
                try:
                    value_26 = local_t2p_l11387_d07fe387d8_22.get()
                    _roots.operands[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _roots.operands[-1].append(value_27)
                    value_25 = value_27
                except PortableFault as value_28:
                    value_24 = value_28
                    value_25 = None
                value_29 = local_t2p_l11387_d07fe387d8_22.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l11383_a7a42e55fc_2.get()
                _roots.operands[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _roots.operands[-1].append(value_32)
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                _roots.operands[-1].append(value_33)
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell("BaseWindow.prototype")
                _roots.operands[-1].append(value_36)
                value_37 = fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b(state)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98(state, value_30, value_35, value_36, value_38)
                _roots.operands[-1].append(value_39)
                if value_24 is not None:
                    raise value_24
                value_25._cell(4).value = _storage._store_37f69ecb266d05(value_25._cell(4).value, value_39)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_40 = _Cell("isFullScreen")
                        value_41 = _Cell("setFullScreen")
                        value_42 = _Cell("isDestroyed")
                        value_43 = _Vector([value_40, value_41, value_42], 3)
                        local_t2p_l11388_33ebf8d089_43 = _roots.bind(_Cell(value_43))
                    finally:
                        _roots.heap.poll()
                    value_45 = _roots.keep(local_t2p_l11388_33ebf8d089_43)
                    value_46 = _roots.keep(value_45)
                local_t2p_l11389_f302b34305_46 = _roots.bind(_Cell(value_46))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11390_1054ea532e_47 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_49 = local_t2p_l11390_1054ea532e_47
                            value_50 = local_t2p_l11389_f302b34305_46.get()
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_52 = len(value_51.cells)
                            value_53 = int(value_52) & ((1 << 64) - 1)
                            value_54 = float(value_53)
                            value_55 = value_49 < value_54
                            value_56 = value_55
                        finally:
                            _roots.heap.poll()
                        if not value_56:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_57 = local_t2p_l11387_d07fe387d8_22.get()
                                _roots.operands[-1].append(value_57)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _roots.operands[-1].append(value_58)
                                value_59 = (value_58._fields[4].get() if value_58._addressed & (1 << 4) else value_58._fields[4])
                                _roots.operands[-1].append(value_59)
                                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                _roots.operands[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = local_t2p_l11389_f302b34305_46.get()
                                _roots.operands[-1].append(value_62)
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _roots.operands[-1].append(value_63)
                                value_64 = local_t2p_l11390_1054ea532e_47
                                value_65 = _roots.keep(value_64)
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
                                _roots.operands[-1].append(value_68)
                                value_69 = local_t2p_l11387_d07fe387d8_22.get()
                                _roots.operands[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _roots.operands[-1].append(value_70)
                                value_71 = local_t2p_l11389_f302b34305_46.get()
                                _roots.operands[-1].append(value_71)
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71.get()
                                _roots.operands[-1].append(value_72)
                                value_73 = local_t2p_l11390_1054ea532e_47
                                value_74 = _roots.keep(value_73)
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
                                _roots.operands[-1].append(value_77)
                                value_78 = fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa(state, value_70, value_77)
                                _roots.operands[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _roots.operands[-1].append(value_79)
                                value_80 = _Cell(True)
                                _roots.operands[-1].append(value_80)
                                value_81 = _Cell(True)
                                _roots.operands[-1].append(value_81)
                                value_82 = _Cell(True)
                                _roots.operands[-1].append(value_82)
                                value_83 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_61, value_68, value_79, value_80, value_81, value_82)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_84 = local_t2p_l11390_1054ea532e_47
                                value_85 = value_84 + 1.0
                                local_t2p_l11390_1054ea532e_47 = value_85
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_86 = local_t2p_l11387_d07fe387d8_22.get()
                value_87 = value_86
                value_88 = Type_t2p_rt_electron_window_transitions_ts_Js_aa3ad9e07a(1, (value_87,))
                _roots.operands[0].append(value_88)
                return value_88
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec = False
def fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec(state, local_t2p_l11391_4eb241701c_0):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec, unit_232313f05355, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec = True
    with state._heap.frame(state, (local_t2p_l11391_4eb241701c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11391_4eb241701c_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_d3a5a68f08cd9b(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("BrowserWindow.prototype")
                        _roots.operands[-1].append(value_9)
                        with _roots.heap.scope_context:
                            try:
                                value_10 = _Cell("constructor")
                                value_11 = _Cell("then")
                                value_12 = _Vector([value_10, value_11], 2)
                                local_t2p_l11392_a8c815d5b4_12 = _roots.bind(_Cell(value_12))
                            finally:
                                _roots.heap.poll()
                            value_14 = _roots.keep(local_t2p_l11392_a8c815d5b4_12)
                            value_15 = _roots.keep(value_14)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(False)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_8, value_9, value_16, value_17)
                        _roots.operands[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
                else:
                    pass
            with _roots.heap.statement_context:
                value_19 = fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b(state)
                _roots.operands[-1].append(value_19)
                local_t2p_l11393_5d6b76da4d_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l11393_5d6b76da4d_19.get()
                _roots.operands[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _roots.operands[-1].append(value_22)
                value_23 = _roots.keep(value_22.capacity)
                try:
                    value_22.cells.append(_Cell("constructor"))
                    value_24 = _roots.keep(len(value_22.cells))
                    value_22.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                    if value_22.capacity != value_23:
                        value_22.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_25 = local_t2p_l11391_4eb241701c_0.get()
                _roots.operands[-1].append(value_25)
                if value_25.tag != 1:
                    raise PortableFault(1, None)
                value_26 = value_25._read(0)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l11391_4eb241701c_0.get()
                _roots.operands[-1].append(value_28)
                if value_28.tag != 1:
                    raise PortableFault(1, None)
                value_29 = value_28._read(0)
                _roots.operands[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _roots.operands[-1].append(value_30)
                value_31 = (value_30._fields[4].get() if value_30._addressed & (1 << 4) else value_30._fields[4])
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("BrowserWindow.prototype")
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l11393_5d6b76da4d_19.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98(state, value_27, value_33, value_34, value_36)
                _roots.operands[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_js_24bb544553 = False
def fn_t2p_rt_electron_window_transitions_ts_js_24bb544553(state, local_t2p_l11394_5740f02bd3_0, local_t2p_l11395_c35cafbe58_1):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_24bb544553"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_24bb544553, unit_51fda80c043a, unit_73e301235121, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_24bb544553:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_24bb544553 = True
    with state._heap.frame(state, (local_t2p_l11394_5740f02bd3_0, local_t2p_l11395_c35cafbe58_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11395_c35cafbe58_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: BrowserWindow requires an allocated receiver")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l11395_c35cafbe58_1.get()
                _roots.operands[-1].append(value_8)
                if value_8.tag != 6:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l11396_16c368f32d_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l11394_5740f02bd3_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._read_tag_d3a5a68f08cd9b(value_13, _roots.operands[-1])
                value_15 = value_14 == 0
                if value_15:
                    with _roots.heap.scope_context:
                        try:
                            value_17 = [_Cell(item) for item in ("webContents", "once", "loadFile", "show", "destroy", "isDestroyed", "then",)]
                            value_18 = _Vector(value_17, 7)
                            local_t2p_l11397_6b9f7a7766_18 = _roots.bind(_Cell(value_18))
                        finally:
                            _roots.heap.poll()
                        value_20 = _roots.keep(local_t2p_l11397_6b9f7a7766_18)
                        value_21 = _roots.keep(value_20)
                    value_16 = value_21
                else:
                    value_22 = fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b(state)
                    _roots.operands[-1].append(value_22)
                    value_16 = value_22
                local_t2p_l11398_6ea7255893_22 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_24 = local_t2p_l11398_6ea7255893_22.get()
                _roots.operands[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _roots.operands[-1].append(value_25)
                value_26 = _roots.keep(value_25.capacity)
                try:
                    value_25.cells.append(_Cell("constructor"))
                    value_27 = _roots.keep(len(value_25.cells))
                    value_25.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                    if value_25.capacity != value_26:
                        value_25.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_28 = local_t2p_l11394_5740f02bd3_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._read_tag_d3a5a68f08cd9b(value_28, _roots.operands[-1])
                value_30 = value_29 == 0
                if value_30:
                    value_32 = local_t2p_l11396_16c368f32d_11.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    value_35 = _Cell("BrowserWindow")
                    _roots.operands[-1].append(value_35)
                    value_36 = local_t2p_l11398_6ea7255893_22.get()
                    _roots.operands[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _roots.operands[-1].append(value_37)
                    value_38 = _Cell(False)
                    _roots.operands[-1].append(value_38)
                    value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_34, value_35, value_37, value_38)
                    _roots.operands[-1].append(value_39)
                    value_31 = value_39
                else:
                    value_40 = local_t2p_l11394_5740f02bd3_0.get()
                    _roots.operands[-1].append(value_40)
                    if value_40.tag != 1:
                        raise PortableFault(1, None)
                    value_41 = value_40._read(0)
                    _roots.operands[-1].append(value_41)
                    value_42 = _Cell(value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = local_t2p_l11396_16c368f32d_11.get()
                    _roots.operands[-1].append(value_43)
                    value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                    _roots.operands[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = _Cell("BrowserWindow")
                    _roots.operands[-1].append(value_46)
                    value_47 = local_t2p_l11398_6ea7255893_22.get()
                    _roots.operands[-1].append(value_47)
                    value_48 = _Cell(value_47)
                    _roots.operands[-1].append(value_48)
                    value_49 = fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98(state, value_42, value_45, value_46, value_48)
                    _roots.operands[-1].append(value_49)
                    value_31 = value_49
                local_t2p_l11399_c36aecb04f_49 = _roots.bind(_Cell(value_31))
            with _roots.heap.statement_context:
                value_51 = local_t2p_l11399_c36aecb04f_49.get()
                _roots.operands[-1].append(value_51)
                value_52 = _storage._read_tag_37f69ecb266d05(value_51, _roots.operands[-1])
                value_53 = value_52 == 6
                if value_53:
                    try:
                        value_54 = None
                        try:
                            value_56 = local_t2p_l11395_c35cafbe58_1.get()
                            if value_56.tag != 6:
                                raise PortableFault(1, None)
                            value_57 = value_56._read(0)
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57.get()
                            value_55 = value_58
                        except PortableFault as value_59:
                            value_54 = value_59
                            value_55 = None
                        value_60 = local_t2p_l11399_c36aecb04f_49.get()
                        if value_60.tag != 6:
                            raise PortableFault(1, None)
                        value_61 = value_60._read(0)
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        value_63 = (value_62._fields[5].get() if value_62._addressed & (1 << 5) else value_62._fields[5])
                        value_64 = _storage._copy_798546d244897c(value_63, False)
                        if value_54 is not None:
                            raise value_54
                        value_55._cell(5).value = _storage._store_798546d244897c(value_55._cell(5).value, value_64)
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_65 = local_t2p_l11395_c35cafbe58_1.get()
                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                _roots.operands[0].append(value_66)
                return value_66
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_js_17bb124003 = False
def fn_t2p_rt_electron_window_transitions_ts_js_17bb124003(state, local_t2p_l11400_46c2c1a639_0, local_t2p_l11401_97f7182935_1, local_t2p_l11402_417363da26_2, local_t2p_l11403_3d1182043a_3) -> None:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_17bb124003"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_17bb124003, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_17bb124003:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_17bb124003 = True
    with state._heap.frame(state, (local_t2p_l11400_46c2c1a639_0, local_t2p_l11401_97f7182935_1, local_t2p_l11402_417363da26_2, local_t2p_l11403_3d1182043a_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l11400_46c2c1a639_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._read_tag_d3a5a68f08cd9b(value_5, _roots.operands[-1])
                value_7 = value_6 == 0
                if value_7:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_8 = local_t2p_l11400_46c2c1a639_0.get()
                if value_8.tag != 1:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                local_t2p_l11404_3a768356ce_9 = _roots.bind(_Cell(value_9))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_11 = local_t2p_l11404_3a768356ce_9.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
                value_14 = _roots.keep(not (value_13))
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l11404_3a768356ce_9.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = local_t2p_l11401_97f7182935_1.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_17, value_20)
                    value_22 = value_21 >= 0.0
                    value_15 = value_22
                if value_15:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("t2p: window transition owner cannot attach this window")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_23)
                        _roots.operands[-1].append(value_24)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = local_t2p_l11404_3a768356ce_9.get()
                _roots.operands[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _roots.operands[-1].append(value_26)
                value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
                _roots.operands[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _roots.operands[-1].append(value_28)
                with _roots.heap.scope_context:
                    try:
                        value_29 = local_t2p_l11401_97f7182935_1.get()
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        value_31 = local_t2p_l11402_417363da26_2.get()
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        value_33 = local_t2p_l11403_3d1182043a_3.get()
                        value_34 = Type_t2p_rt_electron_window_transitions_ts_Pe_58b440b3ad(value_30, value_32, value_33)
                        local_t2p_l11405_de34cb2591_34 = _roots.bind(_Cell(value_34))
                    finally:
                        _roots.heap.poll()
                    value_36 = _roots.keep(local_t2p_l11405_de34cb2591_34)
                    value_37 = _roots.keep(value_36)
                value_38 = _roots.keep(value_28.capacity)
                try:
                    value_28.cells.append(_Cell(value_37))
                    value_39 = _roots.keep(len(value_28.cells))
                    value_28.capacity = value_38 if value_39 <= value_38 else max(value_39, max(1, value_38 * 2))
                    if value_28.capacity != value_38:
                        value_28.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_40 = [_Cell(item) for item in ("blur", "focus", "close", "show", "hide", "minimize", "maximize", "restore",)]
                        value_41 = _Vector(value_40, 8)
                        local_t2p_l11406_323ae2ae51_41 = _roots.bind(_Cell(value_41))
                    finally:
                        _roots.heap.poll()
                    value_43 = _roots.keep(local_t2p_l11406_323ae2ae51_41)
                    value_44 = _roots.keep(value_43)
                local_t2p_l11407_f60798182a_44 = _roots.bind(_Cell(value_44))
            with _roots.heap.statement_context:
                value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell("BrowserWindow native listener table")
                _roots.operands[-1].append(value_48)
                with _roots.heap.scope_context:
                    try:
                        value_49 = [_Cell(item) for item in ("blur", "focus", "close", "show", "hide", "minimize", "maximize", "restore", "closed", "enter-full-screen", "leave-full-screen", "newListener", "removeListener", "error",)]
                        value_50 = _Vector(value_49, 14)
                        local_t2p_l11408_98f52de291_50 = _roots.bind(_Cell(value_50))
                    finally:
                        _roots.heap.poll()
                    value_52 = _roots.keep(local_t2p_l11408_98f52de291_50)
                    value_53 = _roots.keep(value_52)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(False)
                _roots.operands[-1].append(value_55)
                value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_47, value_48, value_54, value_55)
                _roots.operands[-1].append(value_56)
                local_t2p_l11409_d6b7edb2e0_56 = _roots.bind(_Cell(value_56))
            with _roots.heap.statement_context:
                value_58 = local_t2p_l11409_d6b7edb2e0_56.get()
                _roots.operands[-1].append(value_58)
                value_59 = _storage._read_tag_37f69ecb266d05(value_58, _roots.operands[-1])
                value_60 = value_59 != 6
                if value_60:
                    with _roots.heap.statement_context:
                        value_61 = _Cell("t2p: native window listener table needs object storage")
                        _roots.operands[-1].append(value_61)
                        value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_61)
                        _roots.operands[-1].append(value_62)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11410_8d42576503_62 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_64 = local_t2p_l11410_8d42576503_62
                            value_65 = local_t2p_l11407_f60798182a_44.get()
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            value_67 = len(value_66.cells)
                            value_68 = int(value_67) & ((1 << 64) - 1)
                            value_69 = float(value_68)
                            value_70 = value_64 < value_69
                            value_71 = value_70
                        finally:
                            _roots.heap.poll()
                        if not value_71:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_72 = local_t2p_l11409_d6b7edb2e0_56.get()
                                _roots.operands[-1].append(value_72)
                                if value_72.tag != 6:
                                    raise PortableFault(1, None)
                                value_73 = value_72._read(0)
                                _roots.operands[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _roots.operands[-1].append(value_74)
                                value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
                                _roots.operands[-1].append(value_75)
                                if value_75 is None:
                                    raise PortableFault(1, None)
                                value_76 = value_75.get()
                                _roots.operands[-1].append(value_76)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_77 = local_t2p_l11407_f60798182a_44.get()
                                        _roots.operands[-1].append(value_77)
                                        if value_77 is None:
                                            raise PortableFault(1, None)
                                        value_78 = value_77.get()
                                        _roots.operands[-1].append(value_78)
                                        value_79 = local_t2p_l11410_8d42576503_62
                                        value_80 = _roots.keep(value_79)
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
                                        _roots.operands[-1].append(value_83)
                                        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_83)
                                        _roots.operands[-1].append(value_84)
                                        value_85 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_85)
                                        value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_86)
                                        value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_87)
                                        value_88 = local_t2p_l11407_f60798182a_44.get()
                                        _roots.operands[-1].append(value_88)
                                        if value_88 is None:
                                            raise PortableFault(1, None)
                                        value_89 = value_88.get()
                                        _roots.operands[-1].append(value_89)
                                        value_90 = local_t2p_l11410_8d42576503_62
                                        value_91 = _roots.keep(value_90)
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
                                        value_96 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_84, value_85, value_86, value_87, False, True, True, True, value_95))
                                        local_t2p_l11411_8f225752a6_96 = _roots.bind(_Cell(value_96))
                                    value_98 = _roots.keep(local_t2p_l11411_8f225752a6_96)
                                    value_99 = _roots.keep(value_98)
                                value_100 = _roots.keep(value_76.capacity)
                                try:
                                    value_76.cells.append(_Cell(value_99))
                                    value_101 = _roots.keep(len(value_76.cells))
                                    value_76.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                                    if value_76.capacity != value_100:
                                        value_76.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_102 = local_t2p_l11410_8d42576503_62
                                value_103 = value_102 + 1.0
                                local_t2p_l11410_8d42576503_62 = value_103
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_104 = _Cell("")
                _roots.operands[-1].append(value_104)
                value_105 = _Cell(0.0)
                _roots.operands[-1].append(value_105)
                value_106 = _Cell("()=>{this._browserViews.forEach(e=>e.webContents?.close({waitForBeforeUnload:!0}))}")
                _roots.operands[-1].append(value_106)
                value_107 = _Cell(False)
                _roots.operands[-1].append(value_107)
                value_108 = _Cell(True)
                _roots.operands[-1].append(value_108)
                value_109 = local_t2p_l11401_97f7182935_1.get()
                _roots.operands[-1].append(value_109)
                value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                _roots.operands[-1].append(value_110)
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                def value_112(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_113 = capture0.get()
                        value_114 = _storage._copy_37f69ecb266d05(value_113, True)
                        value_115 = _Cell(value_114)
                        return value_112(value_115)
                    return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911), (state, capture0,))
                value_116 = _roots.keep(value_112(value_111))
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_104, value_105, value_106, value_107, value_108, value_117)
                _roots.operands[-1].append(value_118)
                local_t2p_l11412_7869846321_118 = _roots.bind(_Cell(value_118))
            with _roots.heap.statement_context:
                value_120 = local_t2p_l11409_d6b7edb2e0_56.get()
                _roots.operands[-1].append(value_120)
                value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                _roots.operands[-1].append(value_121)
                value_122 = _Cell(value_121)
                _roots.operands[-1].append(value_122)
                value_123 = _Cell("closed")
                _roots.operands[-1].append(value_123)
                value_124 = local_t2p_l11412_7869846321_118.get()
                _roots.operands[-1].append(value_124)
                value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                _roots.operands[-1].append(value_125)
                value_126 = _Cell(value_125)
                _roots.operands[-1].append(value_126)
                value_127 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_122, value_123, value_126)
            with _roots.heap.statement_context:
                value_128 = local_t2p_l11401_97f7182935_1.get()
                _roots.operands[-1].append(value_128)
                value_129 = _storage._copy_37f69ecb266d05(value_128, False)
                _roots.operands[-1].append(value_129)
                value_130 = _Cell(value_129)
                _roots.operands[-1].append(value_130)
                value_131 = _Cell("_events")
                _roots.operands[-1].append(value_131)
                value_132 = local_t2p_l11409_d6b7edb2e0_56.get()
                _roots.operands[-1].append(value_132)
                value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_130, value_131, value_134)
            with _roots.heap.statement_context:
                value_136 = local_t2p_l11401_97f7182935_1.get()
                _roots.operands[-1].append(value_136)
                value_137 = _storage._copy_37f69ecb266d05(value_136, False)
                _roots.operands[-1].append(value_137)
                value_138 = _Cell(value_137)
                _roots.operands[-1].append(value_138)
                value_139 = _Cell("_eventsCount")
                _roots.operands[-1].append(value_139)
                value_140 = _Cell(9.0)
                _roots.operands[-1].append(value_140)
                value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_140)
                _roots.operands[-1].append(value_141)
                value_142 = _Cell(value_141)
                _roots.operands[-1].append(value_142)
                value_143 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_138, value_139, value_142)
            with _roots.heap.statement_context:
                value_144 = local_t2p_l11401_97f7182935_1.get()
                _roots.operands[-1].append(value_144)
                value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                _roots.operands[-1].append(value_145)
                value_146 = _Cell(value_145)
                _roots.operands[-1].append(value_146)
                value_147 = _Cell("_browserViews")
                _roots.operands[-1].append(value_147)
                with _roots.heap.scope_context:
                    try:
                        value_148 = _Vector([], 0)
                        local_t2p_l11413_ddd052e3c6_148 = _roots.bind(_Cell(value_148))
                    finally:
                        _roots.heap.poll()
                    value_150 = _roots.keep(local_t2p_l11413_ddd052e3c6_148)
                    value_151 = _roots.keep(value_150)
                value_152 = _Cell(value_151)
                _roots.operands[-1].append(value_152)
                value_153 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_152)
                _roots.operands[-1].append(value_153)
                value_154 = _Cell(value_153)
                _roots.operands[-1].append(value_154)
                value_155 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_146, value_147, value_154)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269 = False
def fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269(state, local_t2p_l11414_0d6e18900c_0, local_t2p_l11415_7c22c25b03_1, local_t2p_l11416_ad9f239022_2) -> None:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269 = True
    with state._heap.frame(state, (local_t2p_l11414_0d6e18900c_0, local_t2p_l11415_7c22c25b03_1, local_t2p_l11416_ad9f239022_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l11414_0d6e18900c_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._read_tag_d3a5a68f08cd9b(value_4, _roots.operands[-1])
                value_6 = value_5 == 0
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("t2p: window events require their explicit transition owner")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                        _roots.operands[-1].append(value_8)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_9 = local_t2p_l11414_0d6e18900c_0.get()
                if value_9.tag != 1:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                local_t2p_l11417_039ff6ccc3_10 = _roots.bind(_Cell(value_10))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_12 = local_t2p_l11417_039ff6ccc3_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l11415_7c22c25b03_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_13, value_16)
                local_t2p_l11418_19e1cb07d9_17 = value_17
            with _roots.heap.statement_context:
                value_19 = local_t2p_l11418_19e1cb07d9_17
                value_20 = value_19 < 0.0
                if value_20:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l11416_ad9f239022_2.get()
                value_22 = value_21 != "closed"
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l11417_039ff6ccc3_10.get()
                    _roots.operands[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
                    _roots.operands[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l11418_19e1cb07d9_17
                    value_29 = _roots.keep(value_28)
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
                    _roots.operands[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                    _roots.operands[-1].append(value_33)
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.invoke()
                    value_35 = value_34
                    if not value_34:
                        value_36 = local_t2p_l11417_039ff6ccc3_10.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = local_t2p_l11415_7c22c25b03_1.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_37, value_40)
                        value_42 = value_41 < 0.0
                        value_35 = value_42
                    value_23 = value_35
                if value_23:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_43 = local_t2p_l11417_039ff6ccc3_10.get()
                _roots.operands[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _roots.operands[-1].append(value_44)
                value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                _roots.operands[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _roots.operands[-1].append(value_46)
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l11415_7c22c25b03_1.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l11416_ad9f239022_2.get()
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l11417_039ff6ccc3_10.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                def value_55(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502(state, capture0, capture1, capture2)
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _storage._copy_37f69ecb266d05(value_56, True)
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
                _roots.operands[-1].append(value_64)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_window_transitions_ts_js_e21e0aa7ae(state, local_t2p_l11419_f802bab0a9_0, local_t2p_l11420_5d395705f8_1) -> None:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_e21e0aa7ae"
    with state._heap.frame(state, (local_t2p_l11419_f802bab0a9_0, local_t2p_l11420_5d395705f8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11419_f802bab0a9_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_d3a5a68f08cd9b(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                if value_5:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l11419_f802bab0a9_0.get()
                _roots.operands[-1].append(value_6)
                if value_6.tag != 1:
                    raise PortableFault(1, None)
                value_7 = value_6._read(0)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l11420_5d395705f8_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_8, value_11)
                local_t2p_l11421_910a025d47_12 = value_12
            with _roots.heap.statement_context:
                value_14 = local_t2p_l11421_910a025d47_12
                value_15 = value_14 < 0.0
                if value_15:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_16 = local_t2p_l11419_f802bab0a9_0.get()
                if value_16.tag != 1:
                    raise PortableFault(1, None)
                value_17 = value_16._read(0)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                local_t2p_l11422_04b1d47b47_19 = _roots.bind(_Cell(value_19))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    value_21 = local_t2p_l11421_910a025d47_12
                    local_t2p_l11423_563ae171e8_21 = value_21
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_23 = local_t2p_l11423_563ae171e8_21
                            value_24 = value_23 + 1.0
                            value_25 = local_t2p_l11422_04b1d47b47_19.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = len(value_26.cells)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_24 < value_29
                            value_31 = value_30
                        finally:
                            _roots.heap.poll()
                        if not value_31:
                            break
                        try:
                            try:
                                value_32 = None
                                try:
                                    value_34 = local_t2p_l11422_04b1d47b47_19.get()
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    value_33 = value_35
                                except PortableFault as value_36:
                                    value_32 = value_36
                                    value_33 = None
                                value_37 = local_t2p_l11423_563ae171e8_21
                                value_38 = value_37
                                if math.isnan(value_38):
                                    value_38 = 0
                                elif math.isinf(value_38):
                                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                else:
                                    value_38 = int(value_38)
                                value_39 = int(value_38) & ((1 << 64) - 1)
                                value_40 = local_t2p_l11422_04b1d47b47_19.get()
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                value_42 = local_t2p_l11423_563ae171e8_21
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
                                _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_47 = local_t2p_l11423_563ae171e8_21
                                value_48 = value_47 + 1.0
                                local_t2p_l11423_563ae171e8_21 = value_48
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_49 = local_t2p_l11422_04b1d47b47_19.get()
                _roots.operands[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _roots.operands[-1].append(value_50)
                value_51 = _roots.keep(len(value_50.cells))
                value_52 = int(value_51) & ((1 << 64) - 1)
                value_53 = value_52 > 0
                if value_53:
                    with _roots.heap.statement_context:
                        value_54 = local_t2p_l11422_04b1d47b47_19.get()
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l11422_04b1d47b47_19.get()
                        _roots.operands[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _roots.operands[-1].append(value_56)
                        value_57 = _roots.keep(len(value_56.cells))
                        value_58 = int(value_57) & ((1 << 64) - 1)
                        value_59 = value_58 - 1
                        value_60 = int(value_59) & ((1 << 64) - 1)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_61 = value_54.get()
                        _roots.operands[-1].append(value_61)
                        if value_60 < 0 or value_60 > len(value_61.cells):
                            raise PortableFault(1, None)
                        for value_62 in value_61.cells[value_60:]:
                            value_62.clear()
                        del value_61.cells[value_60:]
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_window_transitions_ts_js_ea18daa1e5(state, local_t2p_l11424_2c2ee217cb_0):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_ea18daa1e5"
    with state._heap.frame(state, (local_t2p_l11424_2c2ee217cb_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11424_2c2ee217cb_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_d3a5a68f08cd9b(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                if value_4:
                    with _roots.heap.statement_context:
                        def value_5():
                            def invoke():
                                return fn_t2p_rt_electron_window_transitions_ts_t2_b871190956(state)
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_b871190956, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_b871190956), (state, ))
                        value_6 = _roots.keep(value_5())
                        _roots.operands[0].append(value_6)
                        return value_6
                else:
                    pass
            try:
                value_7 = local_t2p_l11424_2c2ee217cb_0.get()
                if value_7.tag != 1:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                local_t2p_l11425_6bdfea76ff_8 = _roots.bind(_Cell(value_8))
            finally:
                _roots.heap.poll()
            try:
                value_10 = None
                try:
                    value_12 = local_t2p_l11425_6bdfea76ff_8.get()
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
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_15 = _roots.keep(None)
                try:
                    value_17 = local_t2p_l11425_6bdfea76ff_8.get()
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                with _roots.heap.scope_context:
                    try:
                        value_20 = _Vector([], 0)
                        local_t2p_l11426_5458fbb702_20 = _roots.bind(_Cell(value_20))
                    finally:
                        _roots.heap.poll()
                    value_22 = _roots.keep(local_t2p_l11426_5458fbb702_20)
                    value_23 = _roots.keep(value_22)
                if value_15 is not None:
                    raise value_15
                value_16._cell(5).value = value_23
            try:
                value_24 = local_t2p_l11425_6bdfea76ff_8.get()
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
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2(state, local_t2p_l11427_2ae32d8e71_0, local_t2p_l11428_9737887d04_1, local_t2p_l11429_079ea43b5e_2, local_t2p_l11430_1deebfe330_3, local_t2p_l11431_fd8319ad9f_4, local_t2p_l11432_01600aae22_5):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2 = True
    with state._heap.frame(state, (local_t2p_l11427_2ae32d8e71_0, local_t2p_l11428_9737887d04_1, local_t2p_l11429_079ea43b5e_2, local_t2p_l11430_1deebfe330_3, local_t2p_l11431_fd8319ad9f_4, local_t2p_l11432_01600aae22_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l11428_9737887d04_1.get()
                value_8 = value_7 == "setFullScreen"
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l11432_01600aae22_5.get()
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _roots.keep(len(value_11.cells))
                    value_13 = int(value_12) & ((1 << 64) - 1)
                    value_14 = float(value_13)
                    value_15 = value_14 == 0.0
                    value_9 = value_15
                if value_9:
                    with _roots.heap.statement_context:
                        value_16 = _Cell("Insufficient number of arguments.")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_16)
                        _roots.operands[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l11427_2ae32d8e71_0.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l11431_fd8319ad9f_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_19, value_22)
                local_t2p_l11433_b45124d213_23 = value_23
            with _roots.heap.statement_context:
                value_25 = local_t2p_l11433_b45124d213_23
                value_26 = value_25 < 0.0
                if value_26:
                    with _roots.heap.statement_context:
                        value_27 = local_t2p_l11428_9737887d04_1.get()
                        value_28 = value_27 == "isDestroyed"
                        if value_28:
                            value_30 = _Cell(True)
                            _roots.operands[-1].append(value_30)
                            value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_30)
                            _roots.operands[-1].append(value_31)
                            value_29 = value_31
                        else:
                            value_32 = _Cell("Object has been destroyed")
                            _roots.operands[-1].append(value_32)
                            value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_32)
                            _roots.operands[-1].append(value_33)
                            value_29 = value_33
                        _roots.operands[0].append(value_29)
                        return value_29
                else:
                    pass
            try:
                value_34 = local_t2p_l11427_2ae32d8e71_0.get()
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = (value_35._fields[5].get() if value_35._addressed & (1 << 5) else value_35._fields[5])
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                value_38 = local_t2p_l11433_b45124d213_23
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
                local_t2p_l11434_3b4f8336db_41 = _roots.bind(_Cell(value_41))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_43 = local_t2p_l11434_3b4f8336db_41.get()
                _roots.operands[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _roots.operands[-1].append(value_44)
                value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                _roots.operands[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.invoke()
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l11427_2ae32d8e71_0.get()
                    _roots.operands[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = local_t2p_l11431_fd8319ad9f_4.get()
                    _roots.operands[-1].append(value_50)
                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                    _roots.operands[-1].append(value_51)
                    value_52 = _Cell(value_51)
                    _roots.operands[-1].append(value_52)
                    value_53 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_49, value_52)
                    value_54 = value_53 < 0.0
                    value_47 = value_54
                local_t2p_l11435_69a91f939f_54 = value_47
            with _roots.heap.statement_context:
                value_56 = local_t2p_l11428_9737887d04_1.get()
                value_57 = value_56 == "isDestroyed"
                if value_57:
                    with _roots.heap.statement_context:
                        value_58 = local_t2p_l11435_69a91f939f_54
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_59)
                        _roots.operands[-1].append(value_60)
                        _roots.operands[0].append(value_60)
                        return value_60
                else:
                    pass
            with _roots.heap.statement_context:
                value_61 = local_t2p_l11435_69a91f939f_54
                if value_61:
                    with _roots.heap.statement_context:
                        value_62 = _Cell("Object has been destroyed")
                        _roots.operands[-1].append(value_62)
                        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_62)
                        _roots.operands[-1].append(value_63)
                        _roots.operands[0].append(value_63)
                        return value_63
                else:
                    pass
            try:
                value_64 = local_t2p_l11434_3b4f8336db_41.get()
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                local_t2p_l11436_fd8b683ef5_67 = _roots.bind(_Cell(value_67))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_69 = local_t2p_l11428_9737887d04_1.get()
                value_70 = value_69 == "isFullScreen"
                if value_70:
                    with _roots.heap.statement_context:
                        value_71 = local_t2p_l11427_2ae32d8e71_0.get()
                        _roots.operands[-1].append(value_71)
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71.get()
                        _roots.operands[-1].append(value_72)
                        value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                        _roots.operands[-1].append(value_73)
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                        _roots.operands[-1].append(value_75)
                        value_76 = local_t2p_l11436_fd8b683ef5_67.get()
                        _roots.operands[-1].append(value_76)
                        value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                        _roots.operands[-1].append(value_77)
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_78 = value_75.invoke(value_77)
                        value_79 = _Cell(value_78)
                        _roots.operands[-1].append(value_79)
                        value_80 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_79)
                        _roots.operands[-1].append(value_80)
                        _roots.operands[0].append(value_80)
                        return value_80
                else:
                    pass
            with _roots.heap.statement_context:
                value_81 = local_t2p_l11427_2ae32d8e71_0.get()
                _roots.operands[-1].append(value_81)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _roots.operands[-1].append(value_82)
                value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
                _roots.operands[-1].append(value_83)
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                _roots.operands[-1].append(value_84)
                value_85 = (value_84._fields[2].get() if value_84._addressed & (1 << 2) else value_84._fields[2])
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l11436_fd8b683ef5_67.get()
                _roots.operands[-1].append(value_86)
                value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                _roots.operands[-1].append(value_87)
                value_88 = local_t2p_l11432_01600aae22_5.get()
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(0.0)
                _roots.operands[-1].append(value_90)
                value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_89, value_90)
                _roots.operands[-1].append(value_91)
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_92)
                if value_85 is None:
                    raise PortableFault(1, None)
                value_94 = value_85.invoke(value_87, value_93)
            with _roots.heap.statement_context:
                value_95 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_95)
                _roots.operands[0].append(value_95)
                return value_95
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9(state, local_t2p_l11437_ad3f1fa642_0, local_t2p_l11438_38524bbd1c_1, local_t2p_l11439_878866b3f8_2, local_t2p_l11440_d82737236f_3):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9 = True
    with state._heap.frame(state, (local_t2p_l11437_ad3f1fa642_0, local_t2p_l11438_38524bbd1c_1, local_t2p_l11439_878866b3f8_2, local_t2p_l11440_d82737236f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l11440_d82737236f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("webContents")
                _roots.operands[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l11441_5d6ab107d1_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l11441_5d6ab107d1_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 == 1
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l11441_5d6ab107d1_11.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                    value_19 = value_18 == 0
                    value_16 = value_19
                if value_16:
                    with _roots.heap.statement_context:
                        value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_21)
                local_t2p_l11442_52f245864c_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                value_23 = local_t2p_l11442_52f245864c_21.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("waitForBeforeUnload")
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(True)
                _roots.operands[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_25, value_26, value_29)
            with _roots.heap.statement_context:
                value_31 = local_t2p_l11441_5d6ab107d1_11.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("close")
                _roots.operands[-1].append(value_34)
                with _roots.heap.scope_context:
                    try:
                        value_35 = local_t2p_l11442_52f245864c_21.get()
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        value_37 = _Cell(value_36)
                        value_38 = _Vector([value_37], 1)
                        local_t2p_l11443_e8cf4eb460_38 = _roots.bind(_Cell(value_38))
                    finally:
                        _roots.heap.poll()
                    value_40 = _roots.keep(local_t2p_l11443_e8cf4eb460_38)
                    value_41 = _roots.keep(value_40)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_33, value_34, value_42)
                _roots.operands[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911(state, local_t2p_l11444_8fe22d7150_0, local_t2p_l11445_903e36d25e_1, local_t2p_l11446_d133d057c5_2, local_t2p_l11447_eaeed70a91_3, local_t2p_l11448_a1b9aa7750_4):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911 = True
    with state._heap.frame(state, (local_t2p_l11444_8fe22d7150_0, local_t2p_l11445_903e36d25e_1, local_t2p_l11446_d133d057c5_2, local_t2p_l11447_eaeed70a91_3, local_t2p_l11448_a1b9aa7750_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = _Cell("")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(1.0)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("e=>e.webContents?.close({waitForBeforeUnload:!0})")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(True)
                _roots.operands[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_6, value_7, value_8, value_9, value_10, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l11449_1a2e34dae5_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l11444_8fe22d7150_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("_browserViews")
                _roots.operands[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell("forEach")
                _roots.operands[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        value_23 = local_t2p_l11449_1a2e34dae5_14.get()
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        value_25 = _Cell(value_24)
                        value_26 = _Vector([value_25], 1)
                        local_t2p_l11450_4feac1d6f9_26 = _roots.bind(_Cell(value_26))
                    finally:
                        _roots.heap.poll()
                    value_28 = _roots.keep(local_t2p_l11450_4feac1d6f9_26)
                    value_29 = _roots.keep(value_28)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_21, value_22, value_30)
                _roots.operands[-1].append(value_31)
            with _roots.heap.statement_context:
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103(state, local_t2p_l11451_a17427ddeb_0, local_t2p_l11452_216ba3ab17_1):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103, unit_8214ab73f18b, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103:
        from pcc_electron.runtime.units.runtime_source import electron_event_1eb9ab9214 as unit_8214ab73f18b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103 = True
    with state._heap.frame(state, (local_t2p_l11451_a17427ddeb_0, local_t2p_l11452_216ba3ab17_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l11451_a17427ddeb_0.get()
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = local_t2p_l11452_216ba3ab17_1.get()
                        _roots.operands[-1].append(value_7)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345(state, value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _roots.keep(_Vector([value_6, value_12], 2))
                        local_t2p_l11453_9759f160d7_13 = _roots.bind(_Cell(value_13))
                    value_15 = _roots.keep(local_t2p_l11453_9759f160d7_13)
                    value_16 = _roots.keep(value_15)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502(state, local_t2p_l11454_bf6376d323_0, local_t2p_l11455_d4e8e4c106_1, local_t2p_l11456_55d5d7e3aa_2):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502"
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502, unit_3f738d404a83
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502 = True
    with state._heap.frame(state, (local_t2p_l11454_bf6376d323_0, local_t2p_l11455_d4e8e4c106_1, local_t2p_l11456_55d5d7e3aa_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l11454_bf6376d323_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("emit")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l11455_d4e8e4c106_1.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l11456_55d5d7e3aa_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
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
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("BrowserWindow.emit")
                _roots.operands[-1].append(value_19)
                value_20 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_6, value_7, value_18, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_window_transitions_ts_t2_b871190956(state) -> None:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_b871190956"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value
