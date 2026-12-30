# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_event_ts_JsElectronEvent_cec179171b(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6576656e745f7473_s4a73456c656374726f6e4576656e74735f373833"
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
def fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5, unit_4c5cef84dd7f, unit_6ec0dbd18efc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5:
        from pcc_electron.runtime.units.runtime_source import electron_theme_metadata_a357ab6fc9 as unit_4c5cef84dd7f
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5 = True
    try:
        value_3 = unit_4c5cef84dd7f.fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76(state)
        local_t2p_l2_2f5406a576_3 = value_3
        local_t2p_l3_4724bf89c3_4 = 0.0
        while True:
            value_6 = local_t2p_l3_4724bf89c3_4
            value_7 = local_t2p_l2_2f5406a576_3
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
                value_14 = local_t2p_l2_2f5406a576_3
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = local_t2p_l3_4724bf89c3_4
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
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = local_t2p_l0_f2d30b3280_0
                value_23 = value_21 == value_22
                if value_23:
                    value_24 = local_t2p_l2_2f5406a576_3
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24._value if not value_24._state else value_24.get()
                    value_26 = local_t2p_l3_4724bf89c3_4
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
                    value_29 = value_25.cells[value_28]
                    value_29 = value_29._value if not value_29._state else value_29.get()
                    value_30 = local_t2p_l1_135d58562b_1
                    value_31 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, value_29, value_30, True)
                    return value_31
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_32 = local_t2p_l3_4724bf89c3_4
                value_33 = value_32 + 1.0
                local_t2p_l3_4724bf89c3_4 = value_33
            except _Continue:
                continue
            except _Break:
                break
        value_34 = local_t2p_l0_f2d30b3280_0
        value_35 = "t2p: native theme/Event metadata is absent: " + value_34
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_35, True)
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_event_ts_state_1217____77a41ff583 = False
def fn_t2p_rt_electron_event_ts_state_1217____77a41ff583(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_event_ts_state_1217____77a41ff583"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    global _linked_fn_t2p_rt_electron_event_ts_state_1217____77a41ff583, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_event_ts_state_1217____77a41ff583:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_event_ts_state_1217____77a41ff583 = True
    try:
        value_3 = local_t2p_l5_b0cb50bf84_1
        value_4 = value_3.tag
        value_5 = value_4 == 7
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l4_683efe3e44_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
            value_10 = local_t2p_l5_b0cb50bf84_1
            if value_10.tag != 7:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            if not isinstance(value_9, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
            value_12 = id(value_11) in value_9.entries
            value_6 = value_12
        if value_6:
            value_13 = local_t2p_l4_683efe3e44_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
            value_16 = local_t2p_l5_b0cb50bf84_1
            if value_16.tag != 7:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            if not isinstance(value_15, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_15.check(state._heap, value_17, 1, "t2p: invalid weak-table handle")
            value_18 = value_15.entries.get(id(value_17))
            if value_18 is None:
                value_19 = False
            else:
                value_19 = value_18[1]
            value_20 = value_19
            return value_20
        else:
            pass
        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation: Function must be called on an object of type Event", True)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345 = False
def fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345(state, local_t2p_l6_67104717c4_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
    global _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345 = True
    try:
        value_2 = local_t2p_l6_67104717c4_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_5, True)
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_6, True)
        local_t2p_l7_cf2c831fd4_7 = value_7
        value_9 = local_t2p_l7_cf2c831fd4_7
        value_10 = value_9.tag
        value_11 = value_10 == 7
        if value_11:
            value_12 = None
            try:
                value_14 = local_t2p_l7_cf2c831fd4_7
                if value_14.tag != 7:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_13 = value_16
            except PortableFault as value_17:
                value_12 = value_17
                value_13 = None
            if value_12 is not None:
                raise value_12
            value_13._cell(10).value = True
            value_18 = local_t2p_l6_67104717c4_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
            value_21 = local_t2p_l7_cf2c831fd4_7
            if value_21.tag != 7:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            if not isinstance(value_20, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_20.check(state._heap, value_22, 1, "t2p: invalid weak-table handle")
            value_20.set_entry(value_22, False)
        else:
            pass
        value_23 = local_t2p_l7_cf2c831fd4_7
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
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
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        value_3 = _WeakMap(state._heap)
        value_4 = Type_t2p_rt_electron_event_ts_JsElectronEvent_cec179171b(value_1, value_2, value_3)
        local_t2p_l8_73d7c64049_4 = _Cell(value_4)
        value_6 = local_t2p_l8_73d7c64049_4
        value_7 = value_6
        local_t2p_l9_48b1474cb7_7 = value_7
        value_9 = None
        try:
            value_11 = local_t2p_l9_48b1474cb7_7
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        value_14 = local_t2p_l9_48b1474cb7_7
        value_15 = _Cell(value_14)
        def value_16(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                return value_16(value_18)
            return _Function(fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39, invoke, clone, state._function_code(fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39), (state, capture0,))
        value_19 = value_16(value_15)
        value_20 = fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, "Event", value_19, True)
        if value_9 is not None:
            raise value_9
        value_10._cell(0).value = value_20
        value_21 = local_t2p_l9_48b1474cb7_7
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
        value_24 = local_t2p_l9_48b1474cb7_7
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
        value_27 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_23, "prototype", value_26, False, True, False, True)
        value_28 = local_t2p_l9_48b1474cb7_7
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a, invoke, clone, state._function_code(fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a), (state, capture0,))
        value_33 = value_30(value_29)
        value_34 = fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, "Event.prototype.preventDefault", value_33, True)
        local_t2p_l10_bfb1783f2d_34 = value_34
        value_36 = local_t2p_l9_48b1474cb7_7
        value_37 = _Cell(value_36)
        def value_38(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_39 = capture0._value if not capture0._state else capture0.get()
                value_40 = _Cell(value_39)
                return value_38(value_40)
            return _Function(fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c, invoke, clone, state._function_code(fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c), (state, capture0,))
        value_41 = value_38(value_37)
        value_42 = fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, "Event.prototype.defaultPrevented.get", value_41, True)
        local_t2p_l11_3de17e38ad_42 = value_42
        value_44 = unit_4c5cef84dd7f.fn_t2p_rt_electron_theme_metadata_ts_jsThem_239adc1645(state)
        local_t2p_l12_ce5cecb714_44 = value_44
        local_t2p_l13_7c5e0b83ce_45 = 0.0
        while True:
            value_47 = local_t2p_l13_7c5e0b83ce_45
            value_48 = local_t2p_l12_ce5cecb714_44
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = len(value_49.cells)
            value_51 = int(value_50) & ((1 << 64) - 1)
            value_52 = float(value_51)
            value_53 = value_47 < value_52
            value_54 = value_53
            if not value_54:
                break
            try:
                value_55 = local_t2p_l12_ce5cecb714_44
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = local_t2p_l13_7c5e0b83ce_45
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
                local_t2p_l14_1e0578a88a_60 = value_60
                value_62 = local_t2p_l14_1e0578a88a_60
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                value_65 = value_64 == "Event.prototype"
                if value_65:
                    value_66 = local_t2p_l14_1e0578a88a_60
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                    value_69 = value_68 == "defaultPrevented"
                    if value_69:
                        value_70 = local_t2p_l9_48b1474cb7_7
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70._value if not value_70._state else value_70.get()
                        value_72 = (value_71._fields[1].get() if value_71._addressed & (1 << 1) else value_71._fields[1])
                        value_73 = local_t2p_l14_1e0578a88a_60
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73._value if not value_73._state else value_73.get()
                        value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                        value_76 = local_t2p_l11_3de17e38ad_42
                        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        value_78 = local_t2p_l14_1e0578a88a_60
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78._value if not value_78._state else value_78.get()
                        value_80 = (value_79._fields[2].get() if value_79._addressed & (1 << 2) else value_79._fields[2])
                        value_81 = local_t2p_l14_1e0578a88a_60
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81._value if not value_81._state else value_81.get()
                        value_83 = (value_82._fields[3].get() if value_82._addressed & (1 << 3) else value_82._fields[3])
                        value_84 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_72, value_75, value_76, value_77, value_80, value_83, True)
                    else:
                        value_85 = local_t2p_l9_48b1474cb7_7
                        if value_85 is None:
                            raise PortableFault(1, None)
                        value_86 = value_85._value if not value_85._state else value_85.get()
                        value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
                        value_88 = local_t2p_l14_1e0578a88a_60
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88._value if not value_88._state else value_88.get()
                        value_90 = (value_89._fields[1].get() if value_89._addressed & (1 << 1) else value_89._fields[1])
                        value_91 = local_t2p_l14_1e0578a88a_60
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91._value if not value_91._state else value_91.get()
                        value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                        value_94 = value_93 == "constructor"
                        if value_94:
                            value_96 = local_t2p_l9_48b1474cb7_7
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96._value if not value_96._state else value_96.get()
                            value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                            value_95 = value_98
                        else:
                            value_99 = local_t2p_l10_bfb1783f2d_34
                            value_95 = value_99
                        value_100 = local_t2p_l14_1e0578a88a_60
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100._value if not value_100._state else value_100.get()
                        value_102 = (value_101._fields[2].get() if value_101._addressed & (1 << 2) else value_101._fields[2])
                        value_103 = local_t2p_l14_1e0578a88a_60
                        if value_103 is None:
                            raise PortableFault(1, None)
                        value_104 = value_103._value if not value_103._state else value_103.get()
                        value_105 = (value_104._fields[4].get() if value_104._addressed & (1 << 4) else value_104._fields[4])
                        value_106 = local_t2p_l14_1e0578a88a_60
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106._value if not value_106._state else value_106.get()
                        value_108 = (value_107._fields[3].get() if value_107._addressed & (1 << 3) else value_107._fields[3])
                        value_109 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_87, value_90, value_95, value_102, value_105, value_108, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_110 = local_t2p_l13_7c5e0b83ce_45
                value_111 = value_110 + 1.0
                local_t2p_l13_7c5e0b83ce_45 = value_111
            except _Continue:
                continue
            except _Break:
                break
        value_112 = local_t2p_l9_48b1474cb7_7
        return value_112
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, local_t2p_l19_4c1a73dcb3_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
    try:
        value_6 = local_t2p_l15_c11a0aeb31_0
        value_7 = fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345(state, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a = False
def fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, local_t2p_l23_70c7383ef8_3, local_t2p_l24_80c640f929_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a"
    if not _by_value:
        local_t2p_l20_414de710bd_0 = local_t2p_l20_414de710bd_0._value if not local_t2p_l20_414de710bd_0._state else local_t2p_l20_414de710bd_0.get()
        local_t2p_l23_70c7383ef8_3 = local_t2p_l23_70c7383ef8_3._value if not local_t2p_l23_70c7383ef8_3._state else local_t2p_l23_70c7383ef8_3.get()
    global _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a = True
    try:
        value_6 = local_t2p_l20_414de710bd_0
        value_7 = local_t2p_l23_70c7383ef8_3
        value_8 = fn_t2p_rt_electron_event_ts_state_1217____77a41ff583(state, value_6, value_7, True)
        value_9 = local_t2p_l23_70c7383ef8_3
        value_10 = value_9.tag
        value_11 = value_10 == 7
        if value_11:
            value_12 = local_t2p_l20_414de710bd_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
            value_15 = local_t2p_l23_70c7383ef8_3
            if value_15.tag != 7:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
            if not isinstance(value_14, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_14.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
            value_14.set_entry(value_16, True)
        else:
            pass
        value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c = False
def fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l28_fa5f01525c_3 = local_t2p_l28_fa5f01525c_3._value if not local_t2p_l28_fa5f01525c_3._state else local_t2p_l28_fa5f01525c_3.get()
    global _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c = True
    try:
        value_6 = local_t2p_l25_e68f9c066f_0
        value_7 = local_t2p_l28_fa5f01525c_3
        value_8 = fn_t2p_rt_electron_event_ts_state_1217____77a41ff583(state, value_6, value_7, True)
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value
