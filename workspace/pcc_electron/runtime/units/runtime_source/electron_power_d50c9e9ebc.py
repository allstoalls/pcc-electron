# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_power_ts_JsPowerHost_543_fe0197f326(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f706f7765725f7473_s4a73506f776572486f73745f353433"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_create_fa8847b0c3(self):
        return self._cell(0)

    @property
    def _slot_query_a8b771920b(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_power_ts_JsElectronPower_dbd1d2814d(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f706f7765725f7473_s4a73456c656374726f6e506f7765725f363535"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(1)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(2)

    @property
    def _slot_emitter_886f7a3925(self):
        return self._cell(3)

    @property
    def _slot_native_bef32d2c31(self):
        return self._cell(4)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(5)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(6)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(7)

_linked_fn_t2p_rt_electron_power_ts_missing_823____8e0419817c = False
def fn_t2p_rt_electron_power_ts_missing_823____8e0419817c(state):
    "Generated function: fn_t2p_rt_electron_power_ts_missing_823____8e0419817c"
    global _linked_fn_t2p_rt_electron_power_ts_missing_823____8e0419817c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_power_ts_missing_823____8e0419817c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_power_ts_missing_823____8e0419817c = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron powerMonitor requires its native platform host", True)
        return value_1
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_ts_absent_930____72f0b4972c(state):
    "Generated function: fn_t2p_rt_electron_power_ts_absent_930____72f0b4972c"
    try:
        def value_1():
            def invoke():
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4(state)
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke(argument0, argument1):
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke():
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c(state)
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c), (state, ))
        value_6 = value_5()
        value_7 = Type_t2p_rt_electron_power_ts_JsPowerHost_543_fe0197f326(value_2, value_4, value_6)
        local_t2p_l0_f2d30b3280_7 = _Cell(value_7)
        value_9 = local_t2p_l0_f2d30b3280_7
        value_10 = value_9
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f = False
def fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, local_t2p_l1_135d58562b_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
        value_5 = not (value_4)
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron powerMonitor owner has retired", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047 = False
def fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    global _linked_fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047, unit_9255054cf04b, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047 = True
    try:
        value_3 = local_t2p_l2_2f5406a576_0
        value_4 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_3, True)
        value_5 = local_t2p_l2_2f5406a576_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[10].get() if value_8._addressed & (1 << 10) else value_8._fields[10])
        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_11 = local_t2p_l2_2f5406a576_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l4_683efe3e44_15 = _Cell(value_15)
        value_17 = local_t2p_l4_683efe3e44_15
        value_18 = value_17
        value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_9, value_10, value_18, True)
        value_20 = local_t2p_l2_2f5406a576_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_19, value_24, True)
        value_26 = not (value_25)
        if value_26:
            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: changed PowerMonitor superclass requires its original constructor protocol", True)
            return value_27
        else:
            pass
        value_28 = local_t2p_l2_2f5406a576_0
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
        value_33 = local_t2p_l3_4724bf89c3_1
        value_34 = _Vector([], 0)
        local_t2p_l5_b0cb50bf84_34 = _Cell(value_34)
        value_36 = local_t2p_l5_b0cb50bf84_34
        value_37 = value_36
        value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_32, value_33, value_37, True)
        value_39 = local_t2p_l3_4724bf89c3_1
        value_40 = local_t2p_l2_2f5406a576_0
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l3_4724bf89c3_1
        value_43 = _Cell(value_42)
        def value_44(capture0, capture1):
            def invoke():
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6(state, capture0, capture1)
            def clone():
                value_45 = capture0._value if not capture0._state else capture0.get()
                value_46 = _Cell(value_45)
                value_47 = capture1._value if not capture1._state else capture1.get()
                value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                value_49 = _Cell(value_48)
                return value_44(value_46, value_49)
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6), (state, capture0, capture1,))
        value_50 = value_44(value_41, value_43)
        value_51 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_39, "once", value_50, "this.once", True)
        value_52 = local_t2p_l3_4724bf89c3_1
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f = False
def fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f(state, local_t2p_l6_67104717c4_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
    global _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f, unit_fb242695fc4b
    if not _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_c as unit_fb242695fc4b
        _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f = True
    try:
        value_2 = local_t2p_l6_67104717c4_0
        value_3 = unit_fb242695fc4b.fn_t2p_rt_node24_events_ts_jsNode24Emitter__66e5d05eee(state)
        value_4 = fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc(state, value_2, value_3, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc = False
def fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
    global _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc, unit_31f10b67858e, unit_9255054cf04b, unit_a1d34a11e5f0, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d577c6c56bab, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_a as unit_31f10b67858e
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_8 as unit_a1d34a11e5f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_power_metadata_a9df6de2f1 as unit_d577c6c56bab
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc = True
    try:
        value_3 = local_t2p_l8_73d7c64049_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_6, True)
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7, True)
        local_t2p_l9_48b1474cb7_8 = value_8
        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_12 = local_t2p_l9_48b1474cb7_8
        value_13 = local_t2p_l8_73d7c64049_1
        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_15 = fn_t2p_rt_electron_power_ts_absent_930____72f0b4972c(state)
        value_16 = local_t2p_l7_cf2c831fd4_0
        value_17 = Type_t2p_rt_electron_power_ts_JsElectronPower_dbd1d2814d(value_10, value_11, value_12, value_13, value_14, value_15, value_16, True)
        local_t2p_l10_bfb1783f2d_17 = _Cell(value_17)
        value_19 = local_t2p_l10_bfb1783f2d_17
        value_20 = value_19
        local_t2p_l11_3de17e38ad_20 = value_20
        value_22 = unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state)
        local_t2p_l12_ce5cecb714_22 = value_22
        local_t2p_l13_7c5e0b83ce_23 = ""
        local_t2p_l14_1e0578a88a_24 = 0.0
        while True:
            value_26 = local_t2p_l14_1e0578a88a_24
            value_27 = local_t2p_l12_ce5cecb714_22
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = len(value_28.cells)
            value_30 = int(value_29) & ((1 << 64) - 1)
            value_31 = float(value_30)
            value_32 = value_26 < value_31
            value_33 = value_32
            if not value_33:
                break
            try:
                value_34 = local_t2p_l12_ce5cecb714_22
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = local_t2p_l14_1e0578a88a_24
                value_37 = value_36
                if math.isnan(value_37):
                    value_37 = 0
                elif math.isinf(value_37):
                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                else:
                    value_37 = int(value_37)
                value_38 = int(value_37) & ((1 << 64) - 1)
                if value_38 < 0 or value_38 >= len(value_35.cells):
                    raise PortableFault(1, None)
                value_39 = value_35.cells[value_38]
                value_39 = value_39._value if not value_39._state else value_39.get()
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                value_42 = value_41 == "PowerMonitor"
                if value_42:
                    value_43 = local_t2p_l12_ce5cecb714_22
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = local_t2p_l14_1e0578a88a_24
                    value_46 = value_45
                    if math.isnan(value_46):
                        value_46 = 0
                    elif math.isinf(value_46):
                        value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                    else:
                        value_46 = int(value_46)
                    value_47 = int(value_46) & ((1 << 64) - 1)
                    if value_47 < 0 or value_47 >= len(value_44.cells):
                        raise PortableFault(1, None)
                    value_48 = value_44.cells[value_47]
                    value_48 = value_48._value if not value_48._state else value_48.get()
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = (value_49._fields[4].get() if value_49._addressed & (1 << 4) else value_49._fields[4])
                    local_t2p_l13_7c5e0b83ce_23 = value_50
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_51 = local_t2p_l14_1e0578a88a_24
                value_52 = value_51 + 1.0
                local_t2p_l14_1e0578a88a_24 = value_52
            except _Continue:
                continue
            except _Break:
                break
        value_53 = None
        try:
            value_55 = local_t2p_l11_3de17e38ad_20
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_54 = value_56
        except PortableFault as value_57:
            value_53 = value_57
            value_54 = None
        def value_58():
            def invoke(argument0, argument1):
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_58()
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2), (state, ))
        value_59 = value_58()
        value_60 = local_t2p_l11_3de17e38ad_20
        value_61 = _Cell(value_60)
        def value_62(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_63 = capture0._value if not capture0._state else capture0.get()
                value_64 = _Cell(value_63)
                return value_62(value_64)
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58), (state, capture0,))
        value_65 = value_62(value_61)
        value_66 = local_t2p_l13_7c5e0b83ce_23
        value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, "PowerMonitor", 0.0, value_59, value_65, value_66, True)
        if value_53 is not None:
            raise value_53
        value_54._cell(1).value = value_67
        value_68 = local_t2p_l11_3de17e38ad_20
        if value_68 is None:
            raise PortableFault(1, None)
        value_69 = value_68._value if not value_68._state else value_68.get()
        value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
        value_71 = value_70.tag
        value_72 = value_71 == 7
        if value_72:
            value_73 = None
            try:
                value_75 = local_t2p_l11_3de17e38ad_20
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = (value_76._fields[1].get() if value_76._addressed & (1 << 1) else value_76._fields[1])
                if value_77.tag != 7:
                    raise PortableFault(1, None)
                value_78 = (value_77._payload[0] if type(value_77._payload) is tuple else value_77._payload[0].get())
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_74 = value_79
            except PortableFault as value_80:
                value_73 = value_80
                value_74 = None
            value_81 = local_t2p_l8_73d7c64049_1
            if value_81 is None:
                raise PortableFault(1, None)
            value_82 = value_81._value if not value_81._state else value_81.get()
            value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
            if value_73 is not None:
                raise value_73
            value_74._cell(0).value = value_83
            value_84 = local_t2p_l11_3de17e38ad_20
            if value_84 is None:
                raise PortableFault(1, None)
            value_85 = value_84._value if not value_84._state else value_84.get()
            value_86 = (value_85._fields[1].get() if value_85._addressed & (1 << 1) else value_85._fields[1])
            if value_86.tag != 7:
                raise PortableFault(1, None)
            value_87 = (value_86._payload[0] if type(value_86._payload) is tuple else value_86._payload[0].get())
            value_88 = local_t2p_l9_48b1474cb7_8
            value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_87, "prototype", value_88, False, False, False, True)
        else:
            pass
        value_90 = local_t2p_l9_48b1474cb7_8
        value_91 = value_90.tag
        value_92 = value_91 == 7
        if value_92:
            value_93 = local_t2p_l9_48b1474cb7_8
            if value_93.tag != 7:
                raise PortableFault(1, None)
            value_94 = (value_93._payload[0] if type(value_93._payload) is tuple else value_93._payload[0].get())
            value_95 = local_t2p_l11_3de17e38ad_20
            if value_95 is None:
                raise PortableFault(1, None)
            value_96 = value_95._value if not value_95._state else value_95.get()
            value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
            value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_94, "constructor", value_97, False, True, True, True)
        else:
            pass
        value_99 = [_Cell(item) for item in ("getSystemIdleState", "getCurrentThermalState", "getSystemIdleTime", "isOnBatteryPower",)]
        value_100 = _Vector(value_99, 4)
        local_t2p_l15_c11a0aeb31_100 = _Cell(value_100)
        value_102 = local_t2p_l15_c11a0aeb31_100
        value_103 = value_102
        local_t2p_l16_0ee134e0ea_103 = value_103
        local_t2p_l17_abcbcd630c_104 = 0.0
        while True:
            value_106 = local_t2p_l17_abcbcd630c_104
            value_107 = local_t2p_l16_0ee134e0ea_103
            if value_107 is None:
                raise PortableFault(1, None)
            value_108 = value_107._value if not value_107._state else value_107.get()
            value_109 = len(value_108.cells)
            value_110 = int(value_109) & ((1 << 64) - 1)
            value_111 = float(value_110)
            value_112 = value_106 < value_111
            value_113 = value_112
            if not value_113:
                break
            try:
                value_114 = local_t2p_l16_0ee134e0ea_103
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = local_t2p_l17_abcbcd630c_104
                value_117 = value_116
                if math.isnan(value_117):
                    value_117 = 0
                elif math.isinf(value_117):
                    value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                else:
                    value_117 = int(value_117)
                value_118 = int(value_117) & ((1 << 64) - 1)
                if value_118 < 0 or value_118 >= len(value_115.cells):
                    raise PortableFault(1, None)
                value_119 = value_115.cells[value_118]
                value_119 = value_119._value if not value_119._state else value_119.get()
                local_t2p_l18_8601e4b9fd_119 = value_119
                value_121 = unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state)
                value_122 = local_t2p_l18_8601e4b9fd_119
                value_123 = "PowerMonitor.prototype." + value_122
                value_124 = local_t2p_l11_3de17e38ad_20
                value_125 = _Cell(value_124)
                value_126 = local_t2p_l18_8601e4b9fd_119
                value_127 = _Cell(value_126)
                def value_128(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_129 = capture0._value if not capture0._state else capture0.get()
                        value_130 = _Cell(value_129)
                        value_131 = capture1._value if not capture1._state else capture1.get()
                        value_132 = _Cell(value_131)
                        return value_128(value_130, value_132)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac), (state, capture0, capture1,))
                value_133 = value_128(value_125, value_127)
                value_134 = unit_a1d34a11e5f0.fn_t2p_rt_node24_events_ts_jsEmitterCallabl_443f258845(state, value_121, value_123, value_133, True)
                local_t2p_l19_4c1a73dcb3_134 = value_134
                value_136 = local_t2p_l9_48b1474cb7_8
                value_137 = value_136.tag
                value_138 = value_137 == 7
                if value_138:
                    value_139 = local_t2p_l9_48b1474cb7_8
                    if value_139.tag != 7:
                        raise PortableFault(1, None)
                    value_140 = (value_139._payload[0] if type(value_139._payload) is tuple else value_139._payload[0].get())
                    value_141 = local_t2p_l18_8601e4b9fd_119
                    value_142 = local_t2p_l19_4c1a73dcb3_134
                    value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_140, value_141, value_142, False, True, True, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_144 = local_t2p_l17_abcbcd630c_104
                value_145 = value_144 + 1.0
                local_t2p_l17_abcbcd630c_104 = value_145
            except _Continue:
                continue
            except _Break:
                break
        value_146 = unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state)
        value_147 = local_t2p_l11_3de17e38ad_20
        value_148 = _Cell(value_147)
        def value_149(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_150 = capture0._value if not capture0._state else capture0.get()
                value_151 = _Cell(value_150)
                return value_149(value_151)
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0), (state, capture0,))
        value_152 = value_149(value_148)
        value_153 = unit_a1d34a11e5f0.fn_t2p_rt_node24_events_ts_jsEmitterCallabl_443f258845(state, value_146, "PowerMonitor.prototype.onBatteryPower.get", value_152, True)
        local_t2p_l20_414de710bd_153 = value_153
        value_155 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_155 = value_155._value if not value_155._state else value_155.get()
        value_156 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_155, True)
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_158 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_156, value_157, True)
        value_159 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_158, True)
        local_t2p_l21_5df930dc86_159 = value_159
        value_161 = local_t2p_l21_5df930dc86_159
        value_162 = value_161.tag
        value_163 = value_162 == 7
        if value_163:
            value_164 = local_t2p_l21_5df930dc86_159
            if value_164.tag != 7:
                raise PortableFault(1, None)
            value_165 = (value_164._payload[0] if type(value_164._payload) is tuple else value_164._payload[0].get())
            value_166 = local_t2p_l20_414de710bd_153
            value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_165, "get", value_166, True, True, True, True)
            value_168 = local_t2p_l21_5df930dc86_159
            if value_168.tag != 7:
                raise PortableFault(1, None)
            value_169 = (value_168._payload[0] if type(value_168._payload) is tuple else value_168._payload[0].get())
            value_170 = True
            value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
            value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_169, "configurable", value_171, True, True, True, True)
        else:
            pass
        value_173 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
        value_174 = local_t2p_l9_48b1474cb7_8
        value_175 = _Cell(value_174)
        value_176 = local_t2p_l21_5df930dc86_159
        value_177 = _Cell(value_176)
        def value_178(capture0, capture1):
            def invoke():
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a(state, capture0, capture1)
            def clone():
                value_179 = capture0._value if not capture0._state else capture0.get()
                value_180 = _storage._copy_e18b50ad06c684(value_179, True)
                value_181 = _Cell(value_180)
                value_182 = capture1._value if not capture1._state else capture1.get()
                value_183 = _storage._copy_e18b50ad06c684(value_182, True)
                value_184 = _Cell(value_183)
                return value_178(value_181, value_184)
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a), (state, capture0, capture1,))
        value_185 = value_178(value_175, value_177)
        value_186 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_173, "defineProperty", value_185, "Object.defineProperty", True)
        value_187 = local_t2p_l8_73d7c64049_1
        value_188 = local_t2p_l11_3de17e38ad_20
        if value_188 is None:
            raise PortableFault(1, None)
        value_189 = value_188._value if not value_188._state else value_188.get()
        value_190 = (value_189._fields[1].get() if value_189._addressed & (1 << 1) else value_189._fields[1])
        def value_191():
            def invoke():
                return unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565(state)
            def clone():
                return value_191()
            return _Function(unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565, invoke, clone, state._function_code(unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565), (state, ))
        value_192 = value_191()
        value_193 = unit_31f10b67858e.fn_t2p_rt_node24_events_ts_jsEmitterComplet_47258956ca(state, value_187, value_190, "PowerMonitor", value_192, True)
        value_194 = local_t2p_l8_73d7c64049_1
        value_195 = local_t2p_l9_48b1474cb7_8
        def value_196():
            def invoke():
                return unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565(state)
            def clone():
                return value_196()
            return _Function(unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565, invoke, clone, state._function_code(unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565), (state, ))
        value_197 = value_196()
        value_198 = unit_31f10b67858e.fn_t2p_rt_node24_events_ts_jsEmitterComplet_47258956ca(state, value_194, value_195, "PowerMonitor.prototype", value_197, True)
        value_199 = None
        try:
            value_201 = local_t2p_l11_3de17e38ad_20
            if value_201 is None:
                raise PortableFault(1, None)
            value_202 = value_201._value if not value_201._state else value_201.get()
            value_200 = value_202
        except PortableFault as value_203:
            value_199 = value_203
            value_200 = None
        value_204 = local_t2p_l11_3de17e38ad_20
        value_205 = local_t2p_l9_48b1474cb7_8
        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_207 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_205, value_206, True)
        value_208 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_207, True)
        value_209 = fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047(state, value_204, value_208, True)
        if value_199 is not None:
            raise value_199
        value_200._cell(0).value = value_209
        value_210 = local_t2p_l11_3de17e38ad_20
        return value_210
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_ts_jsElectronPower_4c829044a3(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_4c829044a3"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
    try:
        value_3 = local_t2p_l22_ac72df1520_0
        value_4 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_3, True)
        value_5 = None
        try:
            value_7 = local_t2p_l22_ac72df1520_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = local_t2p_l23_70c7383ef8_1
        if value_5 is not None:
            raise value_5
        value_6._cell(5).value = value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335 = False
def fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
        local_t2p_l26_3953cfda15_2 = local_t2p_l26_3953cfda15_2._value if not local_t2p_l26_3953cfda15_2._state else local_t2p_l26_3953cfda15_2.get()
    global _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335 = True
    try:
        value_4 = local_t2p_l24_80c640f929_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[7].get() if value_5._addressed & (1 << 7) else value_5._fields[7])
        value_7 = not (value_6)
        if value_7:
            value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_8
        else:
            pass
        value_9 = local_t2p_l24_80c640f929_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        value_14 = local_t2p_l25_e68f9c066f_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l26_3953cfda15_2
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1):
            def invoke():
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2(state, capture0, capture1)
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _Cell(value_22)
                return value_18(value_21, value_23)
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2), (state, capture0, capture1,))
        value_24 = value_18(value_15, value_17)
        if value_13 is None:
            raise PortableFault(1, None)
        value_25 = value_13.invoke(value_24)
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b = False
def fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b(state, local_t2p_l27_bbe1d21ecf_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
    global _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b = True
    try:
        value_2 = local_t2p_l27_bbe1d21ecf_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
        value_5 = not (value_4)
        if value_5:
            def value_6():
                def invoke():
                    return fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26(state)
                def clone():
                    return value_6()
                return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26), (state, ))
            value_7 = value_6()
            return value_7
        else:
            pass
        value_8 = None
        try:
            value_10 = local_t2p_l27_bbe1d21ecf_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        if value_8 is not None:
            raise value_8
        value_9._cell(7).value = False
        value_13 = local_t2p_l27_bbe1d21ecf_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
        local_t2p_l28_fa5f01525c_15 = value_15
        value_17 = None
        try:
            value_19 = local_t2p_l27_bbe1d21ecf_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_18 = value_20
        except PortableFault as value_21:
            value_17 = value_21
            value_18 = None
        value_22 = fn_t2p_rt_electron_power_ts_absent_930____72f0b4972c(state)
        if value_17 is not None:
            raise value_17
        value_18._cell(5).value = value_22
        value_23 = None
        try:
            value_25 = local_t2p_l27_bbe1d21ecf_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_24 = value_26
        except PortableFault as value_27:
            value_23 = value_27
            value_24 = None
        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        if value_23 is not None:
            raise value_23
        value_24._cell(4).value = value_28
        value_29 = local_t2p_l28_fa5f01525c_15
        value_30 = _Cell(value_29)
        def value_31(capture0):
            def invoke():
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc(state, capture0)
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                return value_31(value_33)
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc), (state, capture0,))
        value_34 = value_31(value_30)
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_ts_jsElectronPower_73259afd4d(state, local_t2p_l29_4c5d1997b2_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_73259afd4d"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
    try:
        value_2 = local_t2p_l29_4c5d1997b2_0
        value_3 = fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b(state, value_2, True)
        local_t2p_l30_f4b3324412_3 = value_3
        value_5 = local_t2p_l30_f4b3324412_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5.invoke()
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4(state):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4"
    try:
        value_1 = fn_t2p_rt_electron_power_ts_missing_823____8e0419817c(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b"
    try:
        value_3 = fn_t2p_rt_electron_power_ts_missing_823____8e0419817c(state)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c(state) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811(state, local_t2p_l33_2273933e52_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
    try:
        value_2 = local_t2p_l33_2273933e52_0
        value_3 = _Cell(value_2)
        value_4 = _Vector([value_3], 1)
        local_t2p_l34_ff37ecc8ca_4 = _Cell(value_4)
        value_6 = local_t2p_l34_ff37ecc8ca_4
        value_7 = value_6
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
        local_t2p_l36_817f2a98e4_1 = local_t2p_l36_817f2a98e4_1._value if not local_t2p_l36_817f2a98e4_1._state else local_t2p_l36_817f2a98e4_1.get()
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99, unit_9255054cf04b, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99 = True
    try:
        value_5 = local_t2p_l35_b2aa569bbd_0
        value_6 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_5, True)
        value_7 = None
        try:
            value_9 = local_t2p_l35_b2aa569bbd_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = local_t2p_l35_b2aa569bbd_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16.invoke()
        if value_7 is not None:
            raise value_7
        value_8._cell(4).value = value_17
        value_18 = local_t2p_l35_b2aa569bbd_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
        local_t2p_l39_f5e4bdac94_20 = value_20
        value_22 = local_t2p_l36_817f2a98e4_1
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "emit", True)
        local_t2p_l40_8779ef86a9_23 = value_23
        value_25 = local_t2p_l40_8779ef86a9_23
        value_26 = local_t2p_l36_817f2a98e4_1
        value_27 = _Cell(value_26)
        def value_28(capture0):
            def invoke():
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811(state, capture0)
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                return value_28(value_31)
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811), (state, capture0,))
        value_32 = value_28(value_27)
        value_33 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_25, "bind", value_32, "this.emit.bind", True)
        local_t2p_l41_2e65edf862_33 = value_33
        value_35 = local_t2p_l39_f5e4bdac94_20
        value_36 = local_t2p_l41_2e65edf862_33
        value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_35, "emit", value_36, True)
        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
        local_t2p_l43_afdf41e8b9_1 = local_t2p_l43_afdf41e8b9_1._value if not local_t2p_l43_afdf41e8b9_1._state else local_t2p_l43_afdf41e8b9_1.get()
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6, unit_a1d34a11e5f0, unit_c5fed1039dd5, unit_d577c6c56bab
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_8 as unit_a1d34a11e5f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source import electron_power_metadata_a9df6de2f1 as unit_d577c6c56bab
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "newListener", True)
        value_4 = _Cell(value_3)
        value_5 = unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state)
        value_6 = local_t2p_l42_cf6373f4d7_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l43_afdf41e8b9_1
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                return value_10(value_12, value_15)
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99), (state, capture0, capture1,))
        value_16 = value_10(value_7, value_9)
        value_17 = unit_a1d34a11e5f0.fn_t2p_rt_node24_events_ts_jsEmitterCallabl_443f258845(state, value_5, "powerBootstrap", value_16, True)
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_4, value_18], 2)
        local_t2p_l44_98e87f3811_19 = _Cell(value_19)
        value_21 = local_t2p_l44_98e87f3811_19
        value_22 = value_21
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Class constructor PowerMonitor cannot be invoked without 'new'", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
    try:
        value_4 = local_t2p_l47_e24738c294_0
        value_5 = local_t2p_l48_6e13c3f6c3_1
        value_6 = fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047(state, value_4, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2, local_t2p_l53_5fc9cb59f5_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
        local_t2p_l51_495981ac44_1 = local_t2p_l51_495981ac44_1._value if not local_t2p_l51_495981ac44_1._state else local_t2p_l51_495981ac44_1.get()
        local_t2p_l53_5fc9cb59f5_3 = local_t2p_l53_5fc9cb59f5_3._value if not local_t2p_l53_5fc9cb59f5_3._state else local_t2p_l53_5fc9cb59f5_3.get()
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac = True
    try:
        value_5 = local_t2p_l50_a93244f920_0
        value_6 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_5, True)
        value_7 = _Vector([], 0)
        local_t2p_l54_0591951947_7 = _Cell(value_7)
        value_9 = local_t2p_l54_0591951947_7
        value_10 = value_9
        local_t2p_l55_88de113ff7_10 = value_10
        value_12 = local_t2p_l51_495981ac44_1
        value_13 = value_12 == "getSystemIdleState"
        if value_13:
            value_14 = local_t2p_l55_88de113ff7_10
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = local_t2p_l53_5fc9cb59f5_3
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_20 > 0.0
            if value_21:
                value_23 = local_t2p_l53_5fc9cb59f5_3
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = 0.0
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_24.cells):
                    raise PortableFault(1, None)
                value_27 = value_24.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                value_22 = value_27
            else:
                value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_22 = value_28
            value_29 = value_15.capacity
            try:
                value_15.cells.append(_Cell(value_22))
                value_30 = len(value_15.cells)
                value_15.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
                if value_15.capacity != value_29:
                    value_15.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_31 = local_t2p_l50_a93244f920_0
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = (value_32._fields[5].get() if value_32._addressed & (1 << 5) else value_32._fields[5])
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
        value_36 = local_t2p_l51_495981ac44_1
        value_37 = local_t2p_l55_88de113ff7_10
        if value_35 is None:
            raise PortableFault(1, None)
        value_38 = value_35.invoke(value_36, value_37)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4(state):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l56_3eec12e389_1 = _Cell(value_1)
        value_3 = local_t2p_l56_3eec12e389_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0"
    if not _by_value:
        local_t2p_l57_b6d032597d_0 = local_t2p_l57_b6d032597d_0._value if not local_t2p_l57_b6d032597d_0._state else local_t2p_l57_b6d032597d_0.get()
        local_t2p_l58_6c79e4146d_1 = local_t2p_l58_6c79e4146d_1._value if not local_t2p_l58_6c79e4146d_1._state else local_t2p_l58_6c79e4146d_1.get()
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0, unit_9255054cf04b
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0 = True
    try:
        value_4 = local_t2p_l57_b6d032597d_0
        value_5 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_4, True)
        value_6 = local_t2p_l58_6c79e4146d_1
        def value_7():
            def invoke():
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4(state)
            def clone():
                return value_7()
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4), (state, ))
        value_8 = value_7()
        value_9 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_6, "isOnBatteryPower", value_8, "this.isOnBatteryPower", True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_0 = local_t2p_l60_9f8a8b22eb_0._value if not local_t2p_l60_9f8a8b22eb_0._state else local_t2p_l60_9f8a8b22eb_0.get()
        local_t2p_l61_2f58a2b6a6_1 = local_t2p_l61_2f58a2b6a6_1._value if not local_t2p_l61_2f58a2b6a6_1._state else local_t2p_l61_2f58a2b6a6_1.get()
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a = True
    try:
        value_3 = local_t2p_l60_9f8a8b22eb_0
        value_4 = _Cell(value_3)
        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "onBatteryPower", True)
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l61_2f58a2b6a6_1
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_4, value_6, value_8], 3)
        local_t2p_l62_b3013a9588_9 = _Cell(value_9)
        value_11 = local_t2p_l62_b3013a9588_9
        value_12 = value_11
        return value_12
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb(state, local_t2p_l63_db453540ac_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
    _leaf_result = None
    value_2 = local_t2p_l63_db453540ac_0
    _leaf_result = value_2
    return _leaf_result

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
        local_t2p_l65_f9c133897b_1 = local_t2p_l65_f9c133897b_1._value if not local_t2p_l65_f9c133897b_1._state else local_t2p_l65_f9c133897b_1.get()
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2, unit_9255054cf04b
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2 = True
    try:
        value_3 = local_t2p_l64_adcd6ff785_0
        value_4 = local_t2p_l65_f9c133897b_1
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke():
                return fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb(state, capture0)
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_3, "emit", value_9, "native.emit", True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26(state) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc(state, local_t2p_l66_5e235f308e_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc"
    if not _by_value:
        local_t2p_l66_5e235f308e_0 = local_t2p_l66_5e235f308e_0._value if not local_t2p_l66_5e235f308e_0._state else local_t2p_l66_5e235f308e_0.get()
    try:
        value_2 = local_t2p_l66_5e235f308e_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4.invoke()
        return None
    except _Return as returned:
        return returned.value
