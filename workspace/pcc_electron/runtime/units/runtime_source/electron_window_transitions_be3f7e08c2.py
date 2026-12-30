# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_window_transitions_ts_Js_0452f77285(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f77696e646f775f7472616e736974696f6e735f7473_s4a7357696e646f775472616e736974696f6e486f73745f363231"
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
    "Source record: t2p_u7432705f72745f656c656374726f6e5f77696e646f775f7472616e736974696f6e735f7473_s506565725f383936"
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
    "Source record: t2p_u7432705f72745f656c656374726f6e5f77696e646f775f7472616e736974696f6e735f7473_s5265616c6d5f393634"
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
    "Source enumeration: t2p_u7432705f72745f656c656374726f6e5f77696e646f775f7472616e736974696f6e735f7473_s4a7357696e646f775472616e736974696f6e42696e64696e675f373830"
    __slots__ = ()
Type_t2p_rt_electron_window_transitions_ts_Js_246302e526._empty_0 = Type_t2p_rt_electron_window_transitions_ts_Js_246302e526(0, ())

class Type_t2p_rt_electron_window_transitions_ts_Js_aa3ad9e07a(_FlatEnum):
    "Source enumeration: t2p_u7432705f72745f656c656374726f6e5f77696e646f775f7472616e736974696f6e735f7473_s4a7357696e646f775472616e736974696f6e735f31313330"
    __slots__ = ()
Type_t2p_rt_electron_window_transitions_ts_Js_aa3ad9e07a._empty_0 = Type_t2p_rt_electron_window_transitions_ts_Js_aa3ad9e07a(0, ())

def fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b(state):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b"
    try:
        value_1 = [_Cell(item) for item in ("webContents", "destroy", "show", "loadFile", "isDestroyed", "isFullScreen", "setFullScreen", "_events", "_eventsCount", "_maxListeners", "_browserViews", "once", "on", "off", "removeListener", "addListener", "rawListeners", "listeners", "listenerCount", "getMaxListeners", "emit", "then",)]
        value_2 = _Vector(value_1, 22)
        local_t2p_l0_f2d30b3280_2 = _Cell(value_2)
        value_4 = local_t2p_l0_f2d30b3280_2
        value_5 = value_4
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98 = False
def fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
        local_t2p_l3_4724bf89c3_2 = local_t2p_l3_4724bf89c3_2._value if not local_t2p_l3_4724bf89c3_2._state else local_t2p_l3_4724bf89c3_2.get()
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98, unit_7b3fe7ddb961, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98 = True
    try:
        value_5 = local_t2p_l2_2f5406a576_1
        value_6 = local_t2p_l3_4724bf89c3_2
        value_7 = local_t2p_l4_683efe3e44_3
        value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_5, value_6, value_7, False, True)
        local_t2p_l5_b0cb50bf84_8 = value_8
        value_10 = local_t2p_l5_b0cb50bf84_8
        value_11 = local_t2p_l1_135d58562b_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1_135d58562b_0
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l1_135d58562b_0
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[4].get() if value_26._addressed & (1 << 4) else value_26._fields[4])
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_16, value_22, value_28], 3)
        local_t2p_l6_67104717c4_29 = _Cell(value_29)
        value_31 = local_t2p_l6_67104717c4_29
        value_32 = value_31
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_10, value_32, True)
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398 = False
def fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
    global _linked_fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398 = True
    try:
        value_3 = local_t2p_l7_cf2c831fd4_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
        if value_5:
            local_t2p_l9_48b1474cb7_5 = 0.0
            while True:
                value_7 = local_t2p_l9_48b1474cb7_5
                value_8 = local_t2p_l7_cf2c831fd4_0
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8._value if not value_8._state else value_8.get()
                value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10._value if not value_10._state else value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_7 < value_14
                value_16 = value_15
                if not value_16:
                    break
                try:
                    value_17 = local_t2p_l8_73d7c64049_1
                    value_18 = local_t2p_l7_cf2c831fd4_0
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20._value if not value_20._state else value_20.get()
                    value_22 = local_t2p_l9_48b1474cb7_5
                    value_23 = value_22
                    if math.isnan(value_23):
                        value_23 = 0
                    elif math.isinf(value_23):
                        value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                    else:
                        value_23 = int(value_23)
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    if value_24 < 0 or value_24 >= len(value_21.cells):
                        raise PortableFault(1, None)
                    value_25 = value_21.cells[value_24]
                    value_25 = value_25._value if not value_25._state else value_25.get()
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25._value if not value_25._state else value_25.get()
                    value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                    value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_27, True)
                    if value_28:
                        value_29 = local_t2p_l9_48b1474cb7_5
                        return value_29
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_30 = local_t2p_l9_48b1474cb7_5
                    value_31 = value_30 + 1.0
                    local_t2p_l9_48b1474cb7_5 = value_31
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_32 = -(1.0)
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa = False
def fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
    global _linked_fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa = True
    try:
        value_3 = local_t2p_l11_3de17e38ad_1
        value_4 = local_t2p_l11_3de17e38ad_1
        value_5 = "function " + value_4
        value_6 = value_5 + "() { [native code] }"
        value_7 = local_t2p_l11_3de17e38ad_1
        value_8 = value_7 != "isDestroyed"
        value_9 = local_t2p_l10_bfb1783f2d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l11_3de17e38ad_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_3, 0.0, value_6, value_8, True, value_18, True)
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_js_a09be47576 = False
def fn_t2p_rt_electron_window_transitions_ts_js_a09be47576(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_a09be47576"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
        local_t2p_l14_1e0578a88a_2 = local_t2p_l14_1e0578a88a_2._value if not local_t2p_l14_1e0578a88a_2._state else local_t2p_l14_1e0578a88a_2.get()
        local_t2p_l15_c11a0aeb31_3 = local_t2p_l15_c11a0aeb31_3._value if not local_t2p_l15_c11a0aeb31_3._state else local_t2p_l15_c11a0aeb31_3.get()
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_a09be47576, unit_6ec0dbd18efc, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_a09be47576:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_a09be47576 = True
    try:
        value_5 = local_t2p_l12_ce5cecb714_0
        value_6 = value_5.tag
        value_7 = value_6 == 0
        if value_7:
            value_8 = Type_t2p_rt_electron_window_transitions_ts_Js_aa3ad9e07a._empty_0
            return value_8
        else:
            pass
        value_9 = local_t2p_l12_ce5cecb714_0
        if value_9.tag != 1:
            raise PortableFault(1, None)
        value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
        value_11 = local_t2p_l13_7c5e0b83ce_1
        value_12 = local_t2p_l14_1e0578a88a_2
        value_13 = local_t2p_l15_c11a0aeb31_3
        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_15 = _Vector([], 0)
        local_t2p_l16_0ee134e0ea_15 = _Cell(value_15)
        value_17 = local_t2p_l16_0ee134e0ea_15
        value_18 = value_17
        value_19 = Type_t2p_rt_electron_window_transitions_ts_Re_2748e882fb(value_10, value_11, value_12, value_13, value_14, value_18, True)
        local_t2p_l17_abcbcd630c_19 = _Cell(value_19)
        value_21 = local_t2p_l17_abcbcd630c_19
        value_22 = value_21
        local_t2p_l18_8601e4b9fd_22 = value_22
        value_24 = None
        try:
            value_26 = local_t2p_l18_8601e4b9fd_22
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_25 = value_27
        except PortableFault as value_28:
            value_24 = value_28
            value_25 = None
        value_29 = local_t2p_l18_8601e4b9fd_22
        value_30 = local_t2p_l14_1e0578a88a_2
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
        value_33 = fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b(state)
        value_34 = fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98(state, value_29, value_32, "BaseWindow.prototype", value_33, True)
        if value_24 is not None:
            raise value_24
        value_25._cell(4).value = value_34
        value_35 = _Cell("isFullScreen")
        value_36 = _Cell("setFullScreen")
        value_37 = _Cell("isDestroyed")
        value_38 = _Vector([value_35, value_36, value_37], 3)
        local_t2p_l19_4c1a73dcb3_38 = _Cell(value_38)
        value_40 = local_t2p_l19_4c1a73dcb3_38
        value_41 = value_40
        local_t2p_l20_414de710bd_41 = value_41
        local_t2p_l21_5df930dc86_42 = 0.0
        while True:
            value_44 = local_t2p_l21_5df930dc86_42
            value_45 = local_t2p_l20_414de710bd_41
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = len(value_46.cells)
            value_48 = int(value_47) & ((1 << 64) - 1)
            value_49 = float(value_48)
            value_50 = value_44 < value_49
            value_51 = value_50
            if not value_51:
                break
            try:
                value_52 = local_t2p_l18_8601e4b9fd_22
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = (value_53._fields[4].get() if value_53._addressed & (1 << 4) else value_53._fields[4])
                value_55 = local_t2p_l20_414de710bd_41
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = local_t2p_l21_5df930dc86_42
                value_58 = value_57
                if math.isnan(value_58):
                    value_58 = 0
                elif math.isinf(value_58):
                    value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                else:
                    value_58 = int(value_58)
                value_59 = int(value_58) & ((1 << 64) - 1)
                if value_59 < 0 or value_59 >= len(value_56.cells):
                    raise PortableFault(1, None)
                value_60 = value_56.cells[value_59]
                value_60 = value_60._value if not value_60._state else value_60.get()
                value_61 = local_t2p_l18_8601e4b9fd_22
                value_62 = local_t2p_l20_414de710bd_41
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = local_t2p_l21_5df930dc86_42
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
                value_67 = value_63.cells[value_66]
                value_67 = value_67._value if not value_67._state else value_67.get()
                value_68 = fn_t2p_rt_electron_window_transitions_ts_na_5aeb0c1afa(state, value_61, value_67, True)
                value_69 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_54, value_60, value_68, True, True, True, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_70 = local_t2p_l21_5df930dc86_42
                value_71 = value_70 + 1.0
                local_t2p_l21_5df930dc86_42 = value_71
            except _Continue:
                continue
            except _Break:
                break
        value_72 = local_t2p_l18_8601e4b9fd_22
        value_73 = value_72
        value_74 = Type_t2p_rt_electron_window_transitions_ts_Js_aa3ad9e07a(1, (value_73,))
        return value_74
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec = False
def fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec(state, local_t2p_l22_ac72df1520_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec = True
    try:
        value_2 = local_t2p_l22_ac72df1520_0
        value_3 = value_2.tag
        value_4 = value_3 == 0
        if value_4:
            value_5 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
            value_5 = value_5._value if not value_5._state else value_5.get()
            value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_5, True)
            value_7 = _Cell("constructor")
            value_8 = _Cell("then")
            value_9 = _Vector([value_7, value_8], 2)
            local_t2p_l23_70c7383ef8_9 = _Cell(value_9)
            value_11 = local_t2p_l23_70c7383ef8_9
            value_12 = value_11
            value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_6, "BrowserWindow.prototype", value_12, False, True)
            return value_13
        else:
            pass
        value_14 = fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b(state)
        local_t2p_l24_80c640f929_14 = value_14
        value_16 = local_t2p_l24_80c640f929_14
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = value_17.capacity
        try:
            value_17.cells.append(_Cell("constructor"))
            value_19 = len(value_17.cells)
            value_17.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
            if value_17.capacity != value_18:
                value_17.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_20 = local_t2p_l22_ac72df1520_0
        if value_20.tag != 1:
            raise PortableFault(1, None)
        value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
        value_22 = local_t2p_l22_ac72df1520_0
        if value_22.tag != 1:
            raise PortableFault(1, None)
        value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
        value_26 = local_t2p_l24_80c640f929_14
        value_27 = fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98(state, value_21, value_25, "BrowserWindow.prototype", value_26, True)
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_js_24bb544553 = False
def fn_t2p_rt_electron_window_transitions_ts_js_24bb544553(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_24bb544553"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_24bb544553, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_24bb544553:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_24bb544553 = True
    try:
        value_3 = local_t2p_l26_3953cfda15_1
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: BrowserWindow requires an allocated receiver", True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l26_3953cfda15_1
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_8, True)
        local_t2p_l27_bbe1d21ecf_9 = value_9
        value_11 = local_t2p_l25_e68f9c066f_0
        value_12 = value_11.tag
        value_13 = value_12 == 0
        if value_13:
            value_15 = [_Cell(item) for item in ("webContents", "once", "loadFile", "show", "destroy", "isDestroyed", "then",)]
            value_16 = _Vector(value_15, 7)
            local_t2p_l28_fa5f01525c_16 = _Cell(value_16)
            value_18 = local_t2p_l28_fa5f01525c_16
            value_19 = value_18
            value_14 = value_19
        else:
            value_20 = fn_t2p_rt_electron_window_transitions_ts_ke_9431d9066b(state)
            value_14 = value_20
        local_t2p_l29_4c5d1997b2_20 = value_14
        value_22 = local_t2p_l29_4c5d1997b2_20
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = value_23.capacity
        try:
            value_23.cells.append(_Cell("constructor"))
            value_25 = len(value_23.cells)
            value_23.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
            if value_23.capacity != value_24:
                value_23.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_26 = local_t2p_l25_e68f9c066f_0
        value_27 = value_26.tag
        value_28 = value_27 == 0
        if value_28:
            value_30 = local_t2p_l27_bbe1d21ecf_9
            value_31 = local_t2p_l29_4c5d1997b2_20
            value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_30, "BrowserWindow", value_31, False, True)
            value_29 = value_32
        else:
            value_33 = local_t2p_l25_e68f9c066f_0
            if value_33.tag != 1:
                raise PortableFault(1, None)
            value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
            value_35 = local_t2p_l27_bbe1d21ecf_9
            value_36 = local_t2p_l29_4c5d1997b2_20
            value_37 = fn_t2p_rt_electron_window_transitions_ts_ho_570c6f4b98(state, value_34, value_35, "BrowserWindow", value_36, True)
            value_29 = value_37
        local_t2p_l30_f4b3324412_37 = value_29
        value_39 = local_t2p_l30_f4b3324412_37
        value_40 = value_39.tag
        value_41 = value_40 == 7
        if value_41:
            value_42 = None
            try:
                value_44 = local_t2p_l26_3953cfda15_1
                if value_44.tag != 7:
                    raise PortableFault(1, None)
                value_45 = (value_44._payload[0] if type(value_44._payload) is tuple else value_44._payload[0].get())
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_43 = value_46
            except PortableFault as value_47:
                value_42 = value_47
                value_43 = None
            value_48 = local_t2p_l30_f4b3324412_37
            if value_48.tag != 7:
                raise PortableFault(1, None)
            value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[6].get() if value_50._addressed & (1 << 6) else value_50._fields[6])
            value_52 = _storage._copy_f170232bf178d6(value_51, False)
            if value_42 is not None:
                raise value_42
            value_43._cell(6).value = _storage._store_f170232bf178d6(value_43._cell(6).value, value_52)
        else:
            pass
        value_53 = local_t2p_l26_3953cfda15_1
        return value_53
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_js_17bb124003 = False
def fn_t2p_rt_electron_window_transitions_ts_js_17bb124003(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_17bb124003"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
        local_t2p_l33_2273933e52_2 = local_t2p_l33_2273933e52_2._value if not local_t2p_l33_2273933e52_2._state else local_t2p_l33_2273933e52_2.get()
        local_t2p_l34_ff37ecc8ca_3 = local_t2p_l34_ff37ecc8ca_3._value if not local_t2p_l34_ff37ecc8ca_3._state else local_t2p_l34_ff37ecc8ca_3.get()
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
    try:
        value_5 = local_t2p_l31_c45a39a612_0
        value_6 = value_5.tag
        value_7 = value_6 == 0
        if value_7:
            return None
        else:
            pass
        value_8 = local_t2p_l31_c45a39a612_0
        if value_8.tag != 1:
            raise PortableFault(1, None)
        value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
        local_t2p_l35_b2aa569bbd_9 = value_9
        value_11 = local_t2p_l35_b2aa569bbd_9
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
        value_14 = not (value_13)
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l35_b2aa569bbd_9
            value_17 = local_t2p_l32_adacdc6612_1
            value_18 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_16, value_17, True)
            value_19 = value_18 >= 0.0
            value_15 = value_19
        if value_15:
            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: window transition owner cannot attach this window", True)
            return None
        else:
            pass
        value_21 = local_t2p_l35_b2aa569bbd_9
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[5].get() if value_22._addressed & (1 << 5) else value_22._fields[5])
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = local_t2p_l32_adacdc6612_1
        value_26 = local_t2p_l33_2273933e52_2
        value_27 = local_t2p_l34_ff37ecc8ca_3
        value_28 = Type_t2p_rt_electron_window_transitions_ts_Pe_58b440b3ad(value_25, value_26, value_27)
        local_t2p_l36_817f2a98e4_28 = _Cell(value_28)
        value_30 = local_t2p_l36_817f2a98e4_28
        value_31 = value_30
        value_32 = value_24.capacity
        try:
            value_24.cells.append(_Cell(value_31))
            value_33 = len(value_24.cells)
            value_24.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
            if value_24.capacity != value_32:
                value_24.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_34 = [_Cell(item) for item in ("blur", "focus", "close", "show", "hide", "minimize", "maximize", "restore",)]
        value_35 = _Vector(value_34, 8)
        local_t2p_l37_91a9f6584d_35 = _Cell(value_35)
        value_37 = local_t2p_l37_91a9f6584d_35
        value_38 = value_37
        local_t2p_l38_1ba6fabe56_38 = value_38
        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_41 = [_Cell(item) for item in ("blur", "focus", "close", "show", "hide", "minimize", "maximize", "restore", "closed", "enter-full-screen", "leave-full-screen", "newListener", "removeListener", "error",)]
        value_42 = _Vector(value_41, 14)
        local_t2p_l39_f5e4bdac94_42 = _Cell(value_42)
        value_44 = local_t2p_l39_f5e4bdac94_42
        value_45 = value_44
        value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_40, "BrowserWindow native listener table", value_45, False, True)
        local_t2p_l40_8779ef86a9_46 = value_46
        value_48 = local_t2p_l40_8779ef86a9_46
        value_49 = value_48.tag
        value_50 = value_49 != 7
        if value_50:
            value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native window listener table needs object storage", True)
            return None
        else:
            pass
        local_t2p_l41_2e65edf862_51 = 0.0
        while True:
            value_53 = local_t2p_l41_2e65edf862_51
            value_54 = local_t2p_l38_1ba6fabe56_38
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = len(value_55.cells)
            value_57 = int(value_56) & ((1 << 64) - 1)
            value_58 = float(value_57)
            value_59 = value_53 < value_58
            value_60 = value_59
            if not value_60:
                break
            try:
                value_61 = local_t2p_l40_8779ef86a9_46
                if value_61.tag != 7:
                    raise PortableFault(1, None)
                value_62 = (value_61._payload[0] if type(value_61._payload) is tuple else value_61._payload[0].get())
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = local_t2p_l38_1ba6fabe56_38
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = local_t2p_l41_2e65edf862_51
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
                value_71 = value_67.cells[value_70]
                value_71 = value_71._value if not value_71._state else value_71.get()
                value_72 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_71, True)
                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_76 = local_t2p_l38_1ba6fabe56_38
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76._value if not value_76._state else value_76.get()
                value_78 = local_t2p_l41_2e65edf862_51
                value_79 = value_78
                if math.isnan(value_79):
                    value_79 = 0
                elif math.isinf(value_79):
                    value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                else:
                    value_79 = int(value_79)
                value_80 = int(value_79) & ((1 << 64) - 1)
                if value_80 < 0 or value_80 >= len(value_77.cells):
                    raise PortableFault(1, None)
                value_81 = value_77.cells[value_80]
                value_81 = value_81._value if not value_81._state else value_81.get()
                value_82 = "BrowserWindow internal " + value_81
                value_83 = value_82 + " listeners need their native source"
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_72, value_73, value_74, value_75, False, True, True, True, value_83)
                local_t2p_l42_cf6373f4d7_84 = _Cell(value_84)
                value_86 = local_t2p_l42_cf6373f4d7_84
                value_87 = value_86
                value_88 = value_65.capacity
                try:
                    value_65.cells.append(_Cell(value_87))
                    value_89 = len(value_65.cells)
                    value_65.capacity = value_88 if value_89 <= value_88 else max(value_89, max(1, value_88 * 2))
                    if value_65.capacity != value_88:
                        value_65.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_90 = local_t2p_l41_2e65edf862_51
                value_91 = value_90 + 1.0
                local_t2p_l41_2e65edf862_51 = value_91
            except _Continue:
                continue
            except _Break:
                break
        value_92 = local_t2p_l32_adacdc6612_1
        value_93 = _Cell(value_92)
        def value_94(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_95 = capture0._value if not capture0._state else capture0.get()
                value_96 = _storage._copy_e18b50ad06c684(value_95, True)
                value_97 = _Cell(value_96)
                return value_94(value_97)
            return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911), (state, capture0,))
        value_98 = value_94(value_93)
        value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{this._browserViews.forEach(e=>e.webContents?.close({waitForBeforeUnload:!0}))}", False, True, value_98, True)
        local_t2p_l43_afdf41e8b9_99 = value_99
        value_101 = local_t2p_l40_8779ef86a9_46
        value_102 = local_t2p_l43_afdf41e8b9_99
        value_103 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_101, "closed", value_102, True)
        value_104 = local_t2p_l32_adacdc6612_1
        value_105 = local_t2p_l40_8779ef86a9_46
        value_106 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_104, "_events", value_105, True)
        value_107 = local_t2p_l32_adacdc6612_1
        value_108 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 9.0, True)
        value_109 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_107, "_eventsCount", value_108, True)
        value_110 = local_t2p_l32_adacdc6612_1
        value_111 = _Vector([], 0)
        local_t2p_l44_98e87f3811_111 = _Cell(value_111)
        value_113 = local_t2p_l44_98e87f3811_111
        value_114 = value_113
        value_115 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_114, True)
        value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_110, "_browserViews", value_115, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269 = False
def fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
        local_t2p_l46_1d7e83e9bb_1 = local_t2p_l46_1d7e83e9bb_1._value if not local_t2p_l46_1d7e83e9bb_1._state else local_t2p_l46_1d7e83e9bb_1.get()
        local_t2p_l47_e24738c294_2 = local_t2p_l47_e24738c294_2._value if not local_t2p_l47_e24738c294_2._state else local_t2p_l47_e24738c294_2.get()
    global _linked_fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269 = True
    try:
        value_4 = local_t2p_l45_43479e4ff3_0
        value_5 = value_4.tag
        value_6 = value_5 == 0
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: window events require their explicit transition owner", True)
            return None
        else:
            pass
        value_8 = local_t2p_l45_43479e4ff3_0
        if value_8.tag != 1:
            raise PortableFault(1, None)
        value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
        local_t2p_l48_6e13c3f6c3_9 = value_9
        value_11 = local_t2p_l48_6e13c3f6c3_9
        value_12 = local_t2p_l46_1d7e83e9bb_1
        value_13 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_11, value_12, True)
        local_t2p_l49_dfa465f779_13 = value_13
        value_15 = local_t2p_l49_dfa465f779_13
        value_16 = value_15 < 0.0
        if value_16:
            return None
        else:
            pass
        value_17 = local_t2p_l47_e24738c294_2
        value_18 = value_17 != "closed"
        value_19 = value_18
        if value_18:
            value_20 = local_t2p_l48_6e13c3f6c3_9
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = local_t2p_l49_dfa465f779_13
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
            value_27 = value_23.cells[value_26]
            value_27 = value_27._value if not value_27._state else value_27.get()
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29.invoke()
            value_31 = value_30
            if not value_30:
                value_32 = local_t2p_l48_6e13c3f6c3_9
                value_33 = local_t2p_l46_1d7e83e9bb_1
                value_34 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_32, value_33, True)
                value_35 = value_34 < 0.0
                value_31 = value_35
            value_19 = value_31
        if value_19:
            return None
        else:
            pass
        value_36 = local_t2p_l48_6e13c3f6c3_9
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
        value_41 = local_t2p_l46_1d7e83e9bb_1
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l47_e24738c294_2
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l48_6e13c3f6c3_9
        value_46 = _Cell(value_45)
        def value_47(capture0, capture1, capture2):
            def invoke():
                return fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502(state, capture0, capture1, capture2)
            def clone():
                value_48 = capture0._value if not capture0._state else capture0.get()
                value_49 = _storage._copy_e18b50ad06c684(value_48, True)
                value_50 = _Cell(value_49)
                value_51 = capture1._value if not capture1._state else capture1.get()
                value_52 = _Cell(value_51)
                value_53 = capture2._value if not capture2._state else capture2.get()
                value_54 = _Cell(value_53)
                return value_47(value_50, value_52, value_54)
            return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502), (state, capture0, capture1, capture2,))
        value_55 = value_47(value_42, value_44, value_46)
        if value_40 is None:
            raise PortableFault(1, None)
        value_56 = value_40.invoke(value_55)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_window_transitions_ts_js_e21e0aa7ae(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_e21e0aa7ae"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
        local_t2p_l51_495981ac44_1 = local_t2p_l51_495981ac44_1._value if not local_t2p_l51_495981ac44_1._state else local_t2p_l51_495981ac44_1.get()
    try:
        value_3 = local_t2p_l50_a93244f920_0
        value_4 = value_3.tag
        value_5 = value_4 == 0
        if value_5:
            return None
        else:
            pass
        value_6 = local_t2p_l50_a93244f920_0
        if value_6.tag != 1:
            raise PortableFault(1, None)
        value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
        value_8 = local_t2p_l51_495981ac44_1
        value_9 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_7, value_8, True)
        local_t2p_l52_4223434bf1_9 = value_9
        value_11 = local_t2p_l52_4223434bf1_9
        value_12 = value_11 < 0.0
        if value_12:
            return None
        else:
            pass
        value_13 = local_t2p_l50_a93244f920_0
        if value_13.tag != 1:
            raise PortableFault(1, None)
        value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[5].get() if value_15._addressed & (1 << 5) else value_15._fields[5])
        local_t2p_l53_5fc9cb59f5_16 = value_16
        value_18 = local_t2p_l52_4223434bf1_9
        local_t2p_l54_0591951947_18 = value_18
        while True:
            value_20 = local_t2p_l54_0591951947_18
            value_21 = value_20 + 1.0
            value_22 = local_t2p_l53_5fc9cb59f5_16
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_21 < value_26
            value_28 = value_27
            if not value_28:
                break
            try:
                value_29 = None
                try:
                    value_31 = local_t2p_l53_5fc9cb59f5_16
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_30 = value_32
                except PortableFault as value_33:
                    value_29 = value_33
                    value_30 = None
                value_34 = local_t2p_l54_0591951947_18
                value_35 = value_34
                if math.isnan(value_35):
                    value_35 = 0
                elif math.isinf(value_35):
                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                else:
                    value_35 = int(value_35)
                value_36 = int(value_35) & ((1 << 64) - 1)
                value_37 = local_t2p_l53_5fc9cb59f5_16
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = local_t2p_l54_0591951947_18
                value_40 = value_39 + 1.0
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                if value_42 < 0 or value_42 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_43 = value_38.cells[value_42]
                value_43 = value_43._value if not value_43._state else value_43.get()
                if value_29 is not None:
                    raise value_29
                if value_36 < 0 or value_36 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_30.cells[value_36].value = value_43
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l54_0591951947_18
                value_45 = value_44 + 1.0
                local_t2p_l54_0591951947_18 = value_45
            except _Continue:
                continue
            except _Break:
                break
        value_46 = local_t2p_l53_5fc9cb59f5_16
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = len(value_47.cells)
        value_49 = int(value_48) & ((1 << 64) - 1)
        value_50 = value_49 > 0
        if value_50:
            value_51 = local_t2p_l53_5fc9cb59f5_16
            value_52 = local_t2p_l53_5fc9cb59f5_16
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = len(value_53.cells)
            value_55 = int(value_54) & ((1 << 64) - 1)
            value_56 = value_55 - 1
            value_57 = int(value_56) & ((1 << 64) - 1)
            if value_51 is None:
                raise PortableFault(1, None)
            value_58 = value_51._value if not value_51._state else value_51.get()
            if value_57 < 0 or value_57 > len(value_58.cells):
                raise PortableFault(1, None)
            for value_59 in value_58.cells[value_57:]:
                value_59.clear()
            del value_58.cells[value_57:]
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_window_transitions_ts_js_ea18daa1e5(state, local_t2p_l55_88de113ff7_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_js_ea18daa1e5"
    if not _by_value:
        local_t2p_l55_88de113ff7_0 = local_t2p_l55_88de113ff7_0._value if not local_t2p_l55_88de113ff7_0._state else local_t2p_l55_88de113ff7_0.get()
    try:
        value_2 = local_t2p_l55_88de113ff7_0
        value_3 = value_2.tag
        value_4 = value_3 == 0
        if value_4:
            def value_5():
                def invoke():
                    return fn_t2p_rt_electron_window_transitions_ts_t2_b871190956(state)
                def clone():
                    return value_5()
                return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_b871190956, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_b871190956), (state, ))
            value_6 = value_5()
            return value_6
        else:
            pass
        value_7 = local_t2p_l55_88de113ff7_0
        if value_7.tag != 1:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        local_t2p_l56_3eec12e389_8 = value_8
        value_10 = None
        try:
            value_12 = local_t2p_l56_3eec12e389_8
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_11 = value_13
        except PortableFault as value_14:
            value_10 = value_14
            value_11 = None
        if value_10 is not None:
            raise value_10
        value_11._cell(6).value = False
        value_15 = None
        try:
            value_17 = local_t2p_l56_3eec12e389_8
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_16 = value_18
        except PortableFault as value_19:
            value_15 = value_19
            value_16 = None
        value_20 = _Vector([], 0)
        local_t2p_l57_b6d032597d_20 = _Cell(value_20)
        value_22 = local_t2p_l57_b6d032597d_20
        value_23 = value_22
        if value_15 is not None:
            raise value_15
        value_16._cell(5).value = value_23
        value_24 = local_t2p_l56_3eec12e389_8
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2(state, local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1, local_t2p_l60_9f8a8b22eb_2, local_t2p_l61_2f58a2b6a6_3, local_t2p_l62_b3013a9588_4, local_t2p_l63_db453540ac_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2"
    if not _by_value:
        local_t2p_l58_6c79e4146d_0 = local_t2p_l58_6c79e4146d_0._value if not local_t2p_l58_6c79e4146d_0._state else local_t2p_l58_6c79e4146d_0.get()
        local_t2p_l59_1390630493_1 = local_t2p_l59_1390630493_1._value if not local_t2p_l59_1390630493_1._state else local_t2p_l59_1390630493_1.get()
        local_t2p_l62_b3013a9588_4 = local_t2p_l62_b3013a9588_4._value if not local_t2p_l62_b3013a9588_4._state else local_t2p_l62_b3013a9588_4.get()
        local_t2p_l63_db453540ac_5 = local_t2p_l63_db453540ac_5._value if not local_t2p_l63_db453540ac_5._state else local_t2p_l63_db453540ac_5.get()
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_ce3102c3d2 = True
    try:
        value_7 = local_t2p_l59_1390630493_1
        value_8 = value_7 == "setFullScreen"
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l63_db453540ac_5
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_14 == 0.0
            value_9 = value_15
        if value_9:
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Insufficient number of arguments.", True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l58_6c79e4146d_0
        value_18 = local_t2p_l62_b3013a9588_4
        value_19 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_17, value_18, True)
        local_t2p_l64_adcd6ff785_19 = value_19
        value_21 = local_t2p_l64_adcd6ff785_19
        value_22 = value_21 < 0.0
        if value_22:
            value_23 = local_t2p_l59_1390630493_1
            value_24 = value_23 == "isDestroyed"
            if value_24:
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
                value_25 = value_26
            else:
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Object has been destroyed", True)
                value_25 = value_27
            return value_25
        else:
            pass
        value_28 = local_t2p_l58_6c79e4146d_0
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[5].get() if value_29._addressed & (1 << 5) else value_29._fields[5])
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = local_t2p_l64_adcd6ff785_19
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
        value_35 = value_31.cells[value_34]
        value_35 = value_35._value if not value_35._state else value_35.get()
        local_t2p_l65_f9c133897b_35 = value_35
        value_37 = local_t2p_l65_f9c133897b_35
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39.invoke()
        value_41 = value_40
        if not value_40:
            value_42 = local_t2p_l58_6c79e4146d_0
            value_43 = local_t2p_l62_b3013a9588_4
            value_44 = fn_t2p_rt_electron_window_transitions_ts_pe_b2edc74398(state, value_42, value_43, True)
            value_45 = value_44 < 0.0
            value_41 = value_45
        local_t2p_l66_5e235f308e_45 = value_41
        value_47 = local_t2p_l59_1390630493_1
        value_48 = value_47 == "isDestroyed"
        if value_48:
            value_49 = local_t2p_l66_5e235f308e_45
            value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_49, True)
            return value_50
        else:
            pass
        value_51 = local_t2p_l66_5e235f308e_45
        if value_51:
            value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Object has been destroyed", True)
            return value_52
        else:
            pass
        value_53 = local_t2p_l65_f9c133897b_35
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
        local_t2p_l67_c324e1f797_55 = value_55
        value_57 = local_t2p_l59_1390630493_1
        value_58 = value_57 == "isFullScreen"
        if value_58:
            value_59 = local_t2p_l58_6c79e4146d_0
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
            value_64 = local_t2p_l67_c324e1f797_55
            if value_63 is None:
                raise PortableFault(1, None)
            value_65 = value_63.invoke(value_64)
            value_66 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_65, True)
            return value_66
        else:
            pass
        value_67 = local_t2p_l58_6c79e4146d_0
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
        value_72 = local_t2p_l67_c324e1f797_55
        value_73 = local_t2p_l63_db453540ac_5
        value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_73, 0.0, True)
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_74, True)
        if value_71 is None:
            raise PortableFault(1, None)
        value_76 = value_71.invoke(value_72, value_75)
        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_77
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9"
    if not _by_value:
        local_t2p_l71_410ee583b3_3 = local_t2p_l71_410ee583b3_3._value if not local_t2p_l71_410ee583b3_3._state else local_t2p_l71_410ee583b3_3.get()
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
    try:
        value_5 = local_t2p_l71_410ee583b3_3
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "webContents", True)
        local_t2p_l72_8a8b358134_7 = value_7
        value_9 = local_t2p_l72_8a8b358134_7
        value_10 = value_9.tag
        value_11 = value_10 == 1
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l72_8a8b358134_7
            value_14 = value_13.tag
            value_15 = value_14 == 0
            value_12 = value_15
        if value_12:
            value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_16
        else:
            pass
        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l73_0c46b7f83c_17 = value_17
        value_19 = local_t2p_l73_0c46b7f83c_17
        value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_19, "waitForBeforeUnload", value_20, True)
        value_22 = local_t2p_l72_8a8b358134_7
        value_23 = local_t2p_l73_0c46b7f83c_17
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l74_dfd2936577_25 = _Cell(value_25)
        value_27 = local_t2p_l74_dfd2936577_25
        value_28 = value_27
        value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_22, "close", value_28, True)
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911"
    if not _by_value:
        local_t2p_l75_8904cfc5f1_0 = local_t2p_l75_8904cfc5f1_0._value if not local_t2p_l75_8904cfc5f1_0._state else local_t2p_l75_8904cfc5f1_0.get()
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_b01ca8a911 = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_54488b3ee9), (state, ))
        value_7 = value_6()
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "e=>e.webContents?.close({waitForBeforeUnload:!0})", False, True, value_7, True)
        local_t2p_l80_57d75c6e32_8 = value_8
        value_10 = local_t2p_l75_8904cfc5f1_0
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "_browserViews", True)
        value_12 = local_t2p_l80_57d75c6e32_8
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l81_ac80d6242e_14 = _Cell(value_14)
        value_16 = local_t2p_l81_ac80d6242e_14
        value_17 = value_16
        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_11, "forEach", value_17, True)
        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
        local_t2p_l83_8862fa430a_1 = local_t2p_l83_8862fa430a_1._value if not local_t2p_l83_8862fa430a_1._state else local_t2p_l83_8862fa430a_1.get()
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103, unit_8214ab73f18b, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103:
        from pcc_electron.runtime.units.runtime_source import electron_event_1eb9ab9214 as unit_8214ab73f18b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103 = True
    try:
        value_3 = local_t2p_l82_620cd159b2_0
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_3, True)
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l83_8862fa430a_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
        value_9 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345(state, value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_5, value_10], 2)
        local_t2p_l84_b80febd6a6_11 = _Cell(value_11)
        value_13 = local_t2p_l84_b80febd6a6_11
        value_14 = value_13
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502 = False
def fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502"
    if not _by_value:
        local_t2p_l85_d19e62c43f_0 = local_t2p_l85_d19e62c43f_0._value if not local_t2p_l85_d19e62c43f_0._state else local_t2p_l85_d19e62c43f_0.get()
        local_t2p_l86_e42fdd540d_1 = local_t2p_l86_e42fdd540d_1._value if not local_t2p_l86_e42fdd540d_1._state else local_t2p_l86_e42fdd540d_1.get()
        local_t2p_l87_b8501ed3b0_2 = local_t2p_l87_b8501ed3b0_2._value if not local_t2p_l87_b8501ed3b0_2._state else local_t2p_l87_b8501ed3b0_2.get()
    global _linked_fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502, unit_9255054cf04b
    if not _linked_fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        _linked_fn_t2p_rt_electron_window_transitions_ts_t2_92c6033502 = True
    try:
        value_4 = local_t2p_l85_d19e62c43f_0
        value_5 = local_t2p_l86_e42fdd540d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l87_b8501ed3b0_2
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke():
                return fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103(state, capture0, capture1)
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _Cell(value_12)
                return value_9(value_11, value_13)
            return _Function(fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103, invoke, clone, state._function_code(fn_t2p_rt_electron_window_transitions_ts_t2_a8d79c9103), (state, capture0, capture1,))
        value_14 = value_9(value_6, value_8)
        value_15 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_4, "emit", value_14, "BrowserWindow.emit", True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_window_transitions_ts_t2_b871190956(state) -> None:
    "Generated function: fn_t2p_rt_electron_window_transitions_ts_t2_b871190956"
    try:
        return None
    except _Return as returned:
        return returned.value
