# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
def fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b = True
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
        value_6 = local_t2p_l0_f2d30b3280_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
        value_9 = local_t2p_l0_f2d30b3280_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[4].get() if value_10._addressed & (1 << 4) else value_10._fields[4])
        value_12 = local_t2p_l0_f2d30b3280_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
        value_15 = local_t2p_l1_135d58562b_1
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_5, value_8, value_11, value_14, True, value_15, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8, unit_978244ecfe9e, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8 = True
    try:
        value_3 = unit_c1a906dfc78e.fn_t2p_rt_electron_image_tray_metadata_ts_j_e68fa6f4a1(state)
        local_t2p_l4_683efe3e44_3 = value_3
        local_t2p_l5_b0cb50bf84_4 = 0.0
        while True:
            value_6 = local_t2p_l5_b0cb50bf84_4
            value_7 = local_t2p_l4_683efe3e44_3
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_6 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l4_683efe3e44_3
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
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
                value_19 = value_15.cells[value_18]
                value_19 = value_19._value if not value_19._state else value_19.get()
                local_t2p_l6_67104717c4_19 = value_19
                value_21 = local_t2p_l6_67104717c4_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l2_2f5406a576_0
                value_25 = value_23 == value_24
                if value_25:
                    value_26 = local_t2p_l6_67104717c4_19
                    value_27 = local_t2p_l3_4724bf89c3_1
                    value_28 = fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, value_26, value_27, True)
                    return value_28
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_29 = local_t2p_l5_b0cb50bf84_4
                value_30 = value_29 + 1.0
                local_t2p_l5_b0cb50bf84_4 = value_30
            except _Continue:
                continue
            except _Break:
                break
        value_31 = local_t2p_l2_2f5406a576_0
        value_32 = "t2p: native desktop callable metadata is absent: " + value_31
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_32, True)
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
    try:
        value_3 = local_t2p_l7_cf2c831fd4_0
        value_4 = local_t2p_l8_73d7c64049_1
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = value_7.clone() if value_7 is not None else None
                value_9 = _Cell(value_8)
                return value_6(value_9)
            return _Function(fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282, invoke, clone, state._function_code(fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282), (state, capture0,))
        value_10 = value_6(value_5)
        value_11 = fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8(state, value_3, value_10, True)
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, local_t2p_l13_7c5e0b83ce_4, local_t2p_l14_1e0578a88a_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
        local_t2p_l10_bfb1783f2d_1 = local_t2p_l10_bfb1783f2d_1._value if not local_t2p_l10_bfb1783f2d_1._state else local_t2p_l10_bfb1783f2d_1.get()
        local_t2p_l11_3de17e38ad_2 = local_t2p_l11_3de17e38ad_2._value if not local_t2p_l11_3de17e38ad_2._state else local_t2p_l11_3de17e38ad_2.get()
        local_t2p_l12_ce5cecb714_3 = local_t2p_l12_ce5cecb714_3._value if not local_t2p_l12_ce5cecb714_3._state else local_t2p_l12_ce5cecb714_3.get()
        local_t2p_l13_7c5e0b83ce_4 = local_t2p_l13_7c5e0b83ce_4._value if not local_t2p_l13_7c5e0b83ce_4._state else local_t2p_l13_7c5e0b83ce_4.get()
        local_t2p_l14_1e0578a88a_5 = local_t2p_l14_1e0578a88a_5._value if not local_t2p_l14_1e0578a88a_5._state else local_t2p_l14_1e0578a88a_5.get()
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2 = True
    try:
        value_7 = local_t2p_l9_48b1474cb7_0
        value_8 = value_7.tag
        value_9 = value_8 == 7
        if value_9:
            value_10 = local_t2p_l9_48b1474cb7_0
            if value_10.tag != 7:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            value_12 = local_t2p_l10_bfb1783f2d_1
            value_13 = local_t2p_l11_3de17e38ad_2
            value_14 = local_t2p_l12_ce5cecb714_3
            value_15 = local_t2p_l13_7c5e0b83ce_4
            value_16 = local_t2p_l14_1e0578a88a_5
            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_11, value_12, value_13, value_14, value_15, value_16, True)
        else:
            value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native desktop data owner is not an object", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, local_t2p_l19_4c1a73dcb3_4, local_t2p_l20_414de710bd_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
        local_t2p_l17_abcbcd630c_2 = local_t2p_l17_abcbcd630c_2._value if not local_t2p_l17_abcbcd630c_2._state else local_t2p_l17_abcbcd630c_2.get()
        local_t2p_l18_8601e4b9fd_3 = local_t2p_l18_8601e4b9fd_3._value if not local_t2p_l18_8601e4b9fd_3._state else local_t2p_l18_8601e4b9fd_3.get()
        local_t2p_l19_4c1a73dcb3_4 = local_t2p_l19_4c1a73dcb3_4._value if not local_t2p_l19_4c1a73dcb3_4._state else local_t2p_l19_4c1a73dcb3_4.get()
        local_t2p_l20_414de710bd_5 = local_t2p_l20_414de710bd_5._value if not local_t2p_l20_414de710bd_5._state else local_t2p_l20_414de710bd_5.get()
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79 = True
    try:
        value_7 = local_t2p_l15_c11a0aeb31_0
        value_8 = value_7.tag
        value_9 = value_8 != 7
        if value_9:
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native accessor owner is not an object", True)
            return None
        else:
            pass
        value_11 = local_t2p_l15_c11a0aeb31_0
        if value_11.tag != 7:
            raise PortableFault(1, None)
        value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
        value_13 = local_t2p_l16_0ee134e0ea_1
        value_14 = local_t2p_l17_abcbcd630c_2
        value_15 = local_t2p_l18_8601e4b9fd_3
        value_16 = local_t2p_l19_4c1a73dcb3_4
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_12, value_13, value_14, value_15, value_16, True)
        local_t2p_l21_5df930dc86_17 = 0.0
        while True:
            value_19 = local_t2p_l21_5df930dc86_17
            value_20 = local_t2p_l15_c11a0aeb31_0
            if value_20.tag != 7:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = value_19 < value_27
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l15_c11a0aeb31_0
                if value_30.tag != 7:
                    raise PortableFault(1, None)
                value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = local_t2p_l21_5df930dc86_17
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
                value_38 = value_34.cells[value_37]
                value_38 = value_38._value if not value_38._state else value_38.get()
                local_t2p_l22_ac72df1520_38 = value_38
                value_40 = local_t2p_l22_ac72df1520_38
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                local_t2p_l23_70c7383ef8_42 = value_42
                value_44 = local_t2p_l23_70c7383ef8_42
                value_45 = value_44.tag
                value_46 = value_45 == 4
                value_47 = value_46
                if value_46:
                    value_48 = local_t2p_l23_70c7383ef8_42
                    if value_48.tag != 4:
                        raise PortableFault(1, None)
                    value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
                    value_50 = local_t2p_l16_0ee134e0ea_1
                    value_51 = value_49 == value_50
                    value_47 = value_51
                if value_47:
                    value_52 = None
                    try:
                        value_54 = local_t2p_l22_ac72df1520_38
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_53 = value_55
                    except PortableFault as value_56:
                        value_52 = value_56
                        value_53 = None
                    value_57 = local_t2p_l20_414de710bd_5
                    if value_52 is not None:
                        raise value_52
                    value_53._cell(7).value = value_57
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_58 = local_t2p_l21_5df930dc86_17
                value_59 = value_58 + 1.0
                local_t2p_l21_5df930dc86_17 = value_59
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
        local_t2p_l26_3953cfda15_2 = local_t2p_l26_3953cfda15_2._value if not local_t2p_l26_3953cfda15_2._state else local_t2p_l26_3953cfda15_2.get()
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272 = True
    try:
        value_4 = unit_c1a906dfc78e.fn_t2p_rt_electron_image_tray_metadata_ts_j_a9af105135(state)
        local_t2p_l27_bbe1d21ecf_4 = value_4
        local_t2p_l28_fa5f01525c_5 = 0.0
        while True:
            value_7 = local_t2p_l28_fa5f01525c_5
            value_8 = local_t2p_l27_bbe1d21ecf_4
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = value_7 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l27_bbe1d21ecf_4
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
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
                value_20 = value_16.cells[value_19]
                value_20 = value_20._value if not value_20._state else value_20.get()
                local_t2p_l29_4c5d1997b2_20 = value_20
                value_22 = local_t2p_l29_4c5d1997b2_20
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                value_25 = local_t2p_l25_e68f9c066f_1
                value_26 = value_24 == value_25
                if value_26:
                    value_27 = local_t2p_l29_4c5d1997b2_20
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                    if value_29:
                        value_30 = local_t2p_l24_80c640f929_0
                        value_31 = local_t2p_l29_4c5d1997b2_20
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31._value if not value_31._state else value_31.get()
                        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                        value_34 = local_t2p_l26_3953cfda15_2
                        value_35 = local_t2p_l29_4c5d1997b2_20
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35._value if not value_35._state else value_35.get()
                        value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                        value_38 = value_37 + ".get"
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_39 = value_34.invoke(value_38)
                        value_40 = local_t2p_l26_3953cfda15_2
                        value_41 = local_t2p_l29_4c5d1997b2_20
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41._value if not value_41._state else value_41.get()
                        value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                        value_44 = value_43 + ".set"
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_45 = value_40.invoke(value_44)
                        value_46 = local_t2p_l29_4c5d1997b2_20
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46._value if not value_46._state else value_46.get()
                        value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                        value_49 = local_t2p_l29_4c5d1997b2_20
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_51 = (value_50._fields[3].get() if value_50._addressed & (1 << 3) else value_50._fields[3])
                        value_52 = fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_30, value_33, value_39, value_45, value_48, value_51, True)
                    else:
                        value_53 = local_t2p_l24_80c640f929_0
                        value_54 = local_t2p_l29_4c5d1997b2_20
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                        value_57 = local_t2p_l26_3953cfda15_2
                        value_58 = local_t2p_l29_4c5d1997b2_20
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58._value if not value_58._state else value_58.get()
                        value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_61 = value_57.invoke(value_60)
                        value_62 = local_t2p_l29_4c5d1997b2_20
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62._value if not value_62._state else value_62.get()
                        value_64 = (value_63._fields[2].get() if value_63._addressed & (1 << 2) else value_63._fields[2])
                        value_65 = local_t2p_l29_4c5d1997b2_20
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65._value if not value_65._state else value_65.get()
                        value_67 = (value_66._fields[4].get() if value_66._addressed & (1 << 4) else value_66._fields[4])
                        value_68 = local_t2p_l29_4c5d1997b2_20
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68._value if not value_68._state else value_68.get()
                        value_70 = (value_69._fields[3].get() if value_69._addressed & (1 << 3) else value_69._fields[3])
                        value_71 = fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_53, value_56, value_61, value_64, value_67, value_70, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_72 = local_t2p_l28_fa5f01525c_5
                value_73 = value_72 + 1.0
                local_t2p_l28_fa5f01525c_5 = value_73
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc = True
    try:
        value_3 = local_t2p_l31_c45a39a612_1
        value_4 = local_t2p_l30_f4b3324412_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_3 >= value_8
        if value_9:
            value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Insufficient number of arguments.", True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l30_f4b3324412_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = local_t2p_l31_c45a39a612_1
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
        value_16 = value_12.cells[value_15]
        value_16 = value_16._value if not value_16._state else value_16.get()
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
        local_t2p_l33_2273933e52_1 = local_t2p_l33_2273933e52_1._value if not local_t2p_l33_2273933e52_1._state else local_t2p_l33_2273933e52_1.get()
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97 = True
    try:
        value_3 = local_t2p_l32_adacdc6612_0
        value_4 = value_3.tag
        value_5 = value_4 == 4
        if value_5:
            value_6 = local_t2p_l32_adacdc6612_0
            if value_6.tag != 4:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            return value_7
        else:
            pass
        value_8 = local_t2p_l33_2273933e52_1
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l32_adacdc6612_0
            value_11 = value_10.tag
            value_12 = value_11 == 1
            value_9 = value_12
        if value_9:
            return ""
        else:
            pass
        value_13 = local_t2p_l32_adacdc6612_0
        value_14 = value_13.tag
        value_15 = value_14 == 0
        if value_15:
            value_16 = "undefined"
        else:
            value_17 = local_t2p_l32_adacdc6612_0
            value_18 = value_17.tag
            value_19 = value_18 == 1
            if value_19:
                value_20 = "null"
            else:
                value_20 = ""
            value_16 = value_20
        local_t2p_l34_ff37ecc8ca_20 = value_16
        value_22 = local_t2p_l34_ff37ecc8ca_20
        value_23 = "Error processing argument at index 0, conversion failure from " + value_22
        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23, True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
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
    try:
        value_1 = unit_fb242695fc4b.fn_t2p_rt_node24_events_ts_jsNode24Emitter__66e5d05eee(state)
        local_t2p_l35_b2aa569bbd_1 = value_1
        value_3 = local_t2p_l35_b2aa569bbd_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_6, True)
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7, True)
        local_t2p_l36_817f2a98e4_8 = value_8
        def value_10():
            def invoke(argument0, argument1):
                return fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_10()
            return _Function(fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb, invoke, clone, state._function_code(fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb), (state, ))
        value_11 = value_10()
        value_12 = fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, "NativeEventEmitter.prototype.constructor", value_11, True)
        local_t2p_l37_91a9f6584d_12 = value_12
        value_14 = local_t2p_l36_817f2a98e4_8
        value_15 = local_t2p_l37_91a9f6584d_12
        value_16 = fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_14, "constructor", value_15, False, True, True, True)
        value_17 = local_t2p_l37_91a9f6584d_12
        value_18 = value_17.tag
        value_19 = value_18 == 7
        if value_19:
            local_t2p_l38_1ba6fabe56_19 = 0.0
            while True:
                value_21 = local_t2p_l38_1ba6fabe56_19
                value_22 = local_t2p_l37_91a9f6584d_12
                if value_22.tag != 7:
                    raise PortableFault(1, None)
                value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = len(value_26.cells)
                value_28 = int(value_27) & ((1 << 64) - 1)
                value_29 = float(value_28)
                value_30 = value_21 < value_29
                value_31 = value_30
                if not value_31:
                    break
                try:
                    value_32 = local_t2p_l37_91a9f6584d_12
                    if value_32.tag != 7:
                        raise PortableFault(1, None)
                    value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[3].get() if value_34._addressed & (1 << 3) else value_34._fields[3])
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = local_t2p_l38_1ba6fabe56_19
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
                    value_40 = value_36.cells[value_39]
                    value_40 = value_40._value if not value_40._state else value_40.get()
                    local_t2p_l39_f5e4bdac94_40 = value_40
                    value_42 = local_t2p_l39_f5e4bdac94_40
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                    local_t2p_l40_8779ef86a9_44 = value_44
                    value_46 = local_t2p_l40_8779ef86a9_44
                    value_47 = value_46.tag
                    value_48 = value_47 == 4
                    value_49 = value_48
                    if value_48:
                        value_50 = local_t2p_l40_8779ef86a9_44
                        if value_50.tag != 4:
                            raise PortableFault(1, None)
                        value_51 = (value_50._payload[0] if type(value_50._payload) is tuple else value_50._payload[0].get())
                        value_52 = value_51 == "prototype"
                        value_49 = value_52
                    if value_49:
                        value_53 = None
                        try:
                            value_55 = local_t2p_l39_f5e4bdac94_40
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55._value if not value_55._state else value_55.get()
                            value_54 = value_56
                        except PortableFault as value_57:
                            value_53 = value_57
                            value_54 = None
                        if value_53 is not None:
                            raise value_53
                        value_54._cell(8).value = "native EventEmitter constructor prototype needs its native template protocol"
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_58 = local_t2p_l38_1ba6fabe56_19
                    value_59 = value_58 + 1.0
                    local_t2p_l38_1ba6fabe56_19 = value_59
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_60 = local_t2p_l35_b2aa569bbd_1
        value_61 = local_t2p_l36_817f2a98e4_8
        value_62 = Type_t2p_rt_electron_native_values_ts_JsElect_70c04487e2(value_60, value_61)
        local_t2p_l41_2e65edf862_62 = _Cell(value_62)
        value_64 = local_t2p_l41_2e65edf862_62
        value_65 = value_64
        return value_65
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
        local_t2p_l43_afdf41e8b9_1 = local_t2p_l43_afdf41e8b9_1._value if not local_t2p_l43_afdf41e8b9_1._state else local_t2p_l43_afdf41e8b9_1.get()
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95 = True
    try:
        value_3 = local_t2p_l42_cf6373f4d7_0
        value_4 = value_3.tag
        value_5 = value_4 == 0
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l42_cf6373f4d7_0
            value_8 = value_7.tag
            value_9 = value_8 == 1
            value_6 = value_9
        if value_6:
            value_10 = local_t2p_l43_afdf41e8b9_1
            return value_10
        else:
            pass
        value_11 = local_t2p_l42_cf6373f4d7_0
        value_12 = value_11.tag
        value_13 = value_12 == 7
        if value_13:
            value_14 = local_t2p_l42_cf6373f4d7_0
            return value_14
        else:
            pass
        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
        value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_17 = local_t2p_l42_cf6373f4d7_0
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l44_98e87f3811_19 = _Cell(value_19)
        value_21 = local_t2p_l44_98e87f3811_19
        value_22 = value_21
        value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_15, value_16, value_22, True)
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
        local_t2p_l48_6e13c3f6c3_3 = local_t2p_l48_6e13c3f6c3_3._value if not local_t2p_l48_6e13c3f6c3_3._state else local_t2p_l48_6e13c3f6c3_3.get()
        local_t2p_l49_dfa465f779_4 = local_t2p_l49_dfa465f779_4._value if not local_t2p_l49_dfa465f779_4._state else local_t2p_l49_dfa465f779_4.get()
    try:
        value_6 = local_t2p_l45_43479e4ff3_0
        value_7 = local_t2p_l48_6e13c3f6c3_3
        value_8 = local_t2p_l49_dfa465f779_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_9 = value_6.invoke(value_7, value_8)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb = False
def fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb"
    global _linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native EventEmitter constructor allocation needs its native template protocol", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
