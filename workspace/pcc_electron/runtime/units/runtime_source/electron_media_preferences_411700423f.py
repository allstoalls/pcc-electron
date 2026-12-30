# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_media_preferences_ts_JsM_6082fdc2e2(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d656469615f707265666572656e6365735f7473_s4a734d65646961416363657373486f73745f343531"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_status_073c1634c4(self):
        return self._cell(0)

    @property
    def _slot_ask_2f2fc7f2e9(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_media_preferences_ts_JsM_d984558836(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d656469615f707265666572656e6365735f7473_s4a734d65646961507265666572656e6365735f353638"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(1)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(2)

def fn_t2p_rt_electron_media_preferences_ts_abs_e4b6af5e20(state):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_abs_e4b6af5e20"
    try:
        def value_1():
            def invoke(argument0):
                return fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50(state, _Cell(argument0))
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke(argument0):
                return fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke():
                return fn_t2p_rt_electron_media_preferences_ts_t2p_261ea52641(state)
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_261ea52641, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_261ea52641), (state, ))
        value_6 = value_5()
        value_7 = Type_t2p_rt_electron_media_preferences_ts_JsM_6082fdc2e2(value_2, value_4, value_6)
        local_t2p_l0_f2d30b3280_7 = _Cell(value_7)
        value_9 = local_t2p_l0_f2d30b3280_7
        value_10 = value_9
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10 = False
def fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
        local_t2p_l3_4724bf89c3_2 = local_t2p_l3_4724bf89c3_2._value if not local_t2p_l3_4724bf89c3_2._state else local_t2p_l3_4724bf89c3_2.get()
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10, unit_4d89f1d7a209, unit_6ec0dbd18efc, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_b5e5486ca7f1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10 = True
    try:
        value_5 = local_t2p_l2_2f5406a576_1
        value_6 = value_5 != "getMediaAccessStatus"
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l2_2f5406a576_1
            value_9 = value_8 != "askForMediaAccess"
            value_7 = value_9
        if value_7:
            value_10 = local_t2p_l2_2f5406a576_1
            value_11 = "t2p: systemPreferences." + value_10
            value_12 = value_11 + " requires its native operation"
            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l4_683efe3e44_3
        value_15 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_14, 0.0, True)
        value_16 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_15, False, True)
        local_t2p_l5_b0cb50bf84_16 = value_16
        value_18 = local_t2p_l3_4724bf89c3_2
        value_19 = local_t2p_l1_135d58562b_0
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_18, value_21, True)
        value_23 = not (value_22)
        if value_23:
            value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation: Function must be called on an object of type SystemPreferences", True)
            return value_24
        else:
            pass
        value_25 = local_t2p_l1_135d58562b_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
        value_28 = not (value_27)
        if value_28:
            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: system preferences owner retired", True)
            return value_29
        else:
            pass
        value_30 = local_t2p_l2_2f5406a576_1
        value_31 = value_30 == "askForMediaAccess"
        if value_31:
            value_32 = local_t2p_l5_b0cb50bf84_16
            value_33 = value_32 == "microphone"
            value_34 = value_33
            if not value_33:
                value_35 = local_t2p_l5_b0cb50bf84_16
                value_36 = value_35 == "camera"
                value_34 = value_36
            if value_34:
                value_37 = local_t2p_l1_135d58562b_0
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                value_42 = local_t2p_l5_b0cb50bf84_16
                if value_41 is None:
                    raise PortableFault(1, None)
                value_43 = value_41.invoke(value_42)
                return value_43
            else:
                pass
            value_44 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_44, "Invalid media type", True)
            value_46 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_320c48d1d1(state, value_45, True)
            return value_46
        else:
            pass
        value_47 = local_t2p_l5_b0cb50bf84_16
        value_48 = value_47 != "microphone"
        value_49 = value_48
        if value_48:
            value_50 = local_t2p_l5_b0cb50bf84_16
            value_51 = value_50 != "camera"
            value_49 = value_51
        value_52 = value_49
        if value_49:
            value_53 = local_t2p_l5_b0cb50bf84_16
            value_54 = value_53 != "screen"
            value_52 = value_54
        if value_52:
            value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_55, "Invalid media type", True)
            value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_56, True)
            return value_57
        else:
            pass
        value_58 = local_t2p_l1_135d58562b_0
        if value_58 is None:
            raise PortableFault(1, None)
        value_59 = value_58._value if not value_58._state else value_58.get()
        value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
        value_63 = local_t2p_l5_b0cb50bf84_16
        if value_62 is None:
            raise PortableFault(1, None)
        value_64 = value_62.invoke(value_63)
        local_t2p_l6_67104717c4_64 = value_64
        value_66 = local_t2p_l6_67104717c4_64
        value_67 = value_66 == "not-determined"
        value_68 = value_67
        if not value_67:
            value_69 = local_t2p_l6_67104717c4_64
            value_70 = value_69 == "granted"
            value_68 = value_70
        value_71 = value_68
        if not value_68:
            value_72 = local_t2p_l6_67104717c4_64
            value_73 = value_72 == "denied"
            value_71 = value_73
        value_74 = value_71
        if not value_71:
            value_75 = local_t2p_l6_67104717c4_64
            value_76 = value_75 == "restricted"
            value_74 = value_76
        value_77 = value_74
        if not value_74:
            value_78 = local_t2p_l6_67104717c4_64
            value_79 = value_78 == "unknown"
            value_77 = value_79
        if value_77:
            value_80 = local_t2p_l6_67104717c4_64
            value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_80, True)
            return value_81
        else:
            pass
        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid native media authorization status", True)
        return value_82
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2 = False
def fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2(state, local_t2p_l7_cf2c831fd4_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
    global _linked_fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2, unit_14928ca5c28c, unit_6ec0dbd18efc, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2 = True
    try:
        value_2 = local_t2p_l7_cf2c831fd4_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_2, value_3, True)
        value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_4, True)
        local_t2p_l8_73d7c64049_5 = value_5
        value_7 = local_t2p_l8_73d7c64049_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_8, True)
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9, True)
        value_11 = fn_t2p_rt_electron_media_preferences_ts_abs_e4b6af5e20(state)
        value_12 = Type_t2p_rt_electron_media_preferences_ts_JsM_d984558836(value_10, value_11, True)
        local_t2p_l9_48b1474cb7_12 = _Cell(value_12)
        value_14 = local_t2p_l9_48b1474cb7_12
        value_15 = value_14
        local_t2p_l10_bfb1783f2d_15 = value_15
        value_17 = local_t2p_l10_bfb1783f2d_15
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
        value_20 = value_19.tag
        value_21 = value_20 == 7
        if value_21:
            value_22 = None
            try:
                value_24 = local_t2p_l10_bfb1783f2d_15
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                if value_26.tag != 7:
                    raise PortableFault(1, None)
                value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_23 = value_28
            except PortableFault as value_29:
                value_22 = value_29
                value_23 = None
            if value_22 is not None:
                raise value_22
            value_23._cell(10).value = True
        else:
            pass
        def value_30():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_30()
            return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026), (state, ))
        value_31 = value_30()
        value_32 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, "SystemPreferences.prototype.constructor", value_31, True)
        local_t2p_l11_3de17e38ad_32 = value_32
        value_34 = local_t2p_l8_73d7c64049_5
        value_35 = local_t2p_l11_3de17e38ad_32
        value_36 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_34, "constructor", value_35, False, True, True, True)
        value_37 = local_t2p_l11_3de17e38ad_32
        value_38 = local_t2p_l8_73d7c64049_5
        value_39 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_37, "prototype", value_38, False, True, False, True)
        value_40 = local_t2p_l10_bfb1783f2d_15
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
        value_43 = local_t2p_l10_bfb1783f2d_15
        value_44 = _Cell(value_43)
        def value_45(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381(state, capture0, _Cell(argument1))
            def clone():
                value_46 = capture0._value if not capture0._state else capture0.get()
                value_47 = _Cell(value_46)
                return value_45(value_47)
            return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381), (state, capture0,))
        value_48 = value_45(value_44)
        value_49 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, value_42, "SystemPreferences.instance", value_48, True)
        value_50 = local_t2p_l10_bfb1783f2d_15
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_jsM_3f6f55ea52 = False
def fn_t2p_rt_electron_media_preferences_ts_jsM_3f6f55ea52(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_jsM_3f6f55ea52"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
    global _linked_fn_t2p_rt_electron_media_preferences_ts_jsM_3f6f55ea52, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_jsM_3f6f55ea52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_media_preferences_ts_jsM_3f6f55ea52 = True
    try:
        value_3 = local_t2p_l12_ce5cecb714_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
        value_6 = not (value_5)
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: cannot bind retired media preferences", True)
            return None
        else:
            pass
        value_8 = None
        try:
            value_10 = local_t2p_l12_ce5cecb714_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        value_13 = local_t2p_l13_7c5e0b83ce_1
        if value_8 is not None:
            raise value_8
        value_9._cell(1).value = value_13
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_media_preferences_ts_jsM_8b5a0fc3ca(state, local_t2p_l14_1e0578a88a_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_jsM_8b5a0fc3ca"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
    try:
        value_2 = local_t2p_l14_1e0578a88a_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
        value_5 = not (value_4)
        if value_5:
            def value_6():
                def invoke():
                    return fn_t2p_rt_electron_media_preferences_ts_t2p_862abba541(state)
                def clone():
                    return value_6()
                return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_862abba541, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_862abba541), (state, ))
            value_7 = value_6()
            return value_7
        else:
            pass
        value_8 = None
        try:
            value_10 = local_t2p_l14_1e0578a88a_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        if value_8 is not None:
            raise value_8
        value_9._cell(2).value = False
        value_13 = local_t2p_l14_1e0578a88a_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
        local_t2p_l15_c11a0aeb31_15 = value_15
        value_17 = None
        try:
            value_19 = local_t2p_l14_1e0578a88a_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_18 = value_20
        except PortableFault as value_21:
            value_17 = value_21
            value_18 = None
        value_22 = fn_t2p_rt_electron_media_preferences_ts_abs_e4b6af5e20(state)
        if value_17 is not None:
            raise value_17
        value_18._cell(1).value = value_22
        value_23 = local_t2p_l15_c11a0aeb31_15
        value_24 = _Cell(value_23)
        def value_25(capture0):
            def invoke():
                return fn_t2p_rt_electron_media_preferences_ts_t2p_aa122cff4d(state, capture0)
            def clone():
                value_26 = capture0._value if not capture0._state else capture0.get()
                value_27 = _Cell(value_26)
                return value_25(value_27)
            return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_aa122cff4d, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_aa122cff4d), (state, capture0,))
        value_28 = value_25(value_24)
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50 = False
def fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50(state, local_t2p_l16_0ee134e0ea_0) -> str:
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50"
    global _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50 = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: media status requires its desktop provider", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563 = False
def fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563(state, local_t2p_l17_abcbcd630c_0):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563"
    global _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563 = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: media authorization requires its desktop provider", True)
        return value_2
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_media_preferences_ts_t2p_261ea52641(state) -> None:
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_261ea52641"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026 = False
def fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026"
    global _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026 = True
    try:
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: SystemPreferences construction needs its native template", True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_media_preferences_ts_t2p_bda3cb924f(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, local_t2p_l25_e68f9c066f_3, local_t2p_l26_3953cfda15_4, local_t2p_l27_bbe1d21ecf_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_bda3cb924f"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
        local_t2p_l26_3953cfda15_4 = local_t2p_l26_3953cfda15_4._value if not local_t2p_l26_3953cfda15_4._state else local_t2p_l26_3953cfda15_4.get()
        local_t2p_l27_bbe1d21ecf_5 = local_t2p_l27_bbe1d21ecf_5._value if not local_t2p_l27_bbe1d21ecf_5._state else local_t2p_l27_bbe1d21ecf_5.get()
    try:
        value_7 = local_t2p_l22_ac72df1520_0
        value_8 = local_t2p_l23_70c7383ef8_1
        value_9 = local_t2p_l26_3953cfda15_4
        value_10 = local_t2p_l27_bbe1d21ecf_5
        value_11 = fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10(state, value_7, value_8, value_9, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381 = False
def fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
    global _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381, unit_14928ca5c28c
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381 = True
    try:
        value_3 = local_t2p_l29_4c5d1997b2_1
        value_4 = "SystemPreferences.instance." + value_3
        value_5 = local_t2p_l28_fa5f01525c_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l29_4c5d1997b2_1
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_t2p_rt_electron_media_preferences_ts_t2p_bda3cb924f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _Cell(value_12)
                return value_9(value_11, value_13)
            return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_bda3cb924f, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_bda3cb924f), (state, capture0, capture1,))
        value_14 = value_9(value_6, value_8)
        value_15 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_4, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_media_preferences_ts_t2p_862abba541(state) -> None:
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_862abba541"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_media_preferences_ts_t2p_aa122cff4d(state, local_t2p_l30_f4b3324412_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_aa122cff4d"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
    try:
        value_2 = local_t2p_l30_f4b3324412_0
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
