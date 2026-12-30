# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(_RecordFields):
    "Source record: t2p_u7432705f72745f636f6e746578745f6272696467655f7473_s4a73427269646765576f726c645f353237"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(0)

class Type_t2p_rt_context_bridge_ts_BridgeCopy_592__9602d6efa9(_RecordFields):
    "Source record: t2p_u7432705f72745f636f6e746578745f6272696467655f7473_s427269646765436f70795f353932"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_from_75857a4589(self):
        return self._cell(0)

    @property
    def _slot_to_663ea1bfff(self):
        return self._cell(1)

    @property
    def _slot_sources_878a52fc5f(self):
        return self._cell(2)

    @property
    def _slot_copies_c62d184346(self):
        return self._cell(3)

def fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_state_685____bf40623515"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        value_4 = local_t2p_l1_135d58562b_1
        value_5 = _Vector([], 0)
        local_t2p_l2_2f5406a576_5 = _Cell(value_5)
        value_7 = local_t2p_l2_2f5406a576_5
        value_8 = value_7
        value_9 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_9 = _Cell(value_9)
        value_11 = local_t2p_l3_4724bf89c3_9
        value_12 = value_11
        value_13 = Type_t2p_rt_context_bridge_ts_BridgeCopy_592__9602d6efa9(value_3, value_4, value_8, value_12)
        local_t2p_l4_683efe3e44_13 = _Cell(value_13)
        value_15 = local_t2p_l4_683efe3e44_13
        value_16 = value_15
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840 = False
def fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
    global _linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840 = True
    try:
        value_3 = local_t2p_l5_b0cb50bf84_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l5_b0cb50bf84_0
            if value_7.tag != 7:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
            value_11 = _storage._read_tag_f170232bf178d6(value_10, None)
            value_12 = value_11 != 12
            value_6 = value_12
        if value_6:
            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: contextBridge non-Error throws need original conversion evidence", True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l5_b0cb50bf84_0
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "message", True)
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_15, True)
        local_t2p_l7_cf2c831fd4_16 = value_16
        value_18 = local_t2p_l6_67104717c4_1
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
        value_21 = local_t2p_l7_cf2c831fd4_16
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke():
                return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26(state, capture0)
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                return value_23(value_25)
            return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26), (state, capture0,))
        value_26 = value_23(value_22)
        if value_20 is None:
            raise PortableFault(1, None)
        value_27 = value_20.invoke(value_26)
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19 = False
def fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19"
    if not _by_value:
        local_t2p_l8_73d7c64049_0 = local_t2p_l8_73d7c64049_0._value if not local_t2p_l8_73d7c64049_0._state else local_t2p_l8_73d7c64049_0.get()
        local_t2p_l9_48b1474cb7_1 = local_t2p_l9_48b1474cb7_1._value if not local_t2p_l9_48b1474cb7_1._state else local_t2p_l9_48b1474cb7_1.get()
    global _linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19, unit_1939b7e81368, unit_232313f05355, unit_276a81d31fb4, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19 = True
    try:
        value_3 = local_t2p_l9_48b1474cb7_1
        value_4 = value_3.tag
        value_5 = value_4 == 6
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: contextBridge Symbol transport needs original conversion evidence", True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l9_48b1474cb7_1
        value_8 = value_7.tag
        value_9 = value_8 != 7
        if value_9:
            value_10 = local_t2p_l9_48b1474cb7_1
            return value_10
        else:
            pass
        local_t2p_l10_bfb1783f2d_10 = 0.0
        while True:
            value_12 = local_t2p_l10_bfb1783f2d_10
            value_13 = local_t2p_l8_73d7c64049_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = len(value_16.cells)
            value_18 = int(value_17) & ((1 << 64) - 1)
            value_19 = float(value_18)
            value_20 = value_12 < value_19
            value_21 = value_20
            if not value_21:
                break
            try:
                value_22 = local_t2p_l8_73d7c64049_0
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l10_bfb1783f2d_10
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
                value_30 = local_t2p_l9_48b1474cb7_1
                value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_29, value_30, True)
                if value_31:
                    value_32 = local_t2p_l8_73d7c64049_0
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = local_t2p_l10_bfb1783f2d_10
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
                    return value_39
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_40 = local_t2p_l10_bfb1783f2d_10
                value_41 = value_40 + 1.0
                local_t2p_l10_bfb1783f2d_10 = value_41
            except _Continue:
                continue
            except _Break:
                break
        value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l11_3de17e38ad_42 = _Cell(value_42)
        value_44 = local_t2p_l9_48b1474cb7_1
        value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_44, True)
        if value_45:
            value_46 = local_t2p_l8_73d7c64049_0
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
            value_51 = local_t2p_l8_73d7c64049_0
            value_52 = _Cell(value_51)
            value_53 = local_t2p_l9_48b1474cb7_1
            value_54 = _Cell(value_53)
            def value_55(capture0, capture1):
                def invoke():
                    return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26(state, capture0, capture1)
                def clone():
                    value_56 = capture0._value if not capture0._state else capture0.get()
                    value_57 = _Cell(value_56)
                    value_58 = capture1._value if not capture1._state else capture1.get()
                    value_59 = _storage._copy_e18b50ad06c684(value_58, True)
                    value_60 = _Cell(value_59)
                    return value_55(value_57, value_60)
                return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26), (state, capture0, capture1,))
            value_61 = value_55(value_52, value_54)
            if value_50 is None:
                raise PortableFault(1, None)
            value_62 = value_50.invoke(value_61)
            local_t2p_l11_3de17e38ad_42._value = value_62
            local_t2p_l11_3de17e38ad_42._state = 0
        else:
            value_63 = local_t2p_l9_48b1474cb7_1
            if value_63.tag != 7:
                raise PortableFault(1, None)
            value_64 = (value_63._payload[0] if type(value_63._payload) is tuple else value_63._payload[0].get())
            if value_64 is None:
                raise PortableFault(1, None)
            value_65 = value_64._value if not value_64._state else value_64.get()
            value_66 = (value_65._fields[6].get() if value_65._addressed & (1 << 6) else value_65._fields[6])
            value_67 = _storage._read_tag_f170232bf178d6(value_66, None)
            value_68 = value_67 == 23
            if value_68:
                value_69 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                local_t2p_l12_ce5cecb714_69 = value_69
                value_71 = local_t2p_l12_ce5cecb714_69
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71._value if not value_71._state else value_71.get()
                value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                local_t2p_l11_3de17e38ad_42._value = value_73
                local_t2p_l11_3de17e38ad_42._state = 0
                value_74 = local_t2p_l9_48b1474cb7_1
                value_75 = local_t2p_l8_73d7c64049_0
                value_76 = _Cell(value_75)
                value_77 = local_t2p_l12_ce5cecb714_69
                value_78 = _Cell(value_77)
                def value_79(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_80 = capture0._value if not capture0._state else capture0.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture1._value if not capture1._state else capture1.get()
                        value_83 = _Cell(value_82)
                        return value_79(value_81, value_83)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb), (state, capture0, capture1,))
                value_84 = value_79(value_76, value_78)
                value_85 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_84, True)
                value_86 = local_t2p_l8_73d7c64049_0
                value_87 = _Cell(value_86)
                value_88 = local_t2p_l12_ce5cecb714_69
                value_89 = _Cell(value_88)
                def value_90(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_91 = capture0._value if not capture0._state else capture0.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture1._value if not capture1._state else capture1.get()
                        value_94 = _Cell(value_93)
                        return value_90(value_92, value_94)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34), (state, capture0, capture1,))
                value_95 = value_90(value_87, value_89)
                value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_95, True)
                value_97 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, value_74, value_85, value_96, True)
            else:
                value_98 = local_t2p_l9_48b1474cb7_1
                if value_98.tag != 7:
                    raise PortableFault(1, None)
                value_99 = (value_98._payload[0] if type(value_98._payload) is tuple else value_98._payload[0].get())
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99._value if not value_99._state else value_99.get()
                value_101 = (value_100._fields[6].get() if value_100._addressed & (1 << 6) else value_100._fields[6])
                value_102 = _storage._read_tag_f170232bf178d6(value_101, None)
                value_103 = value_102 == 12
                if value_103:
                    value_104 = local_t2p_l9_48b1474cb7_1
                    value_105 = local_t2p_l8_73d7c64049_0
                    if value_105 is None:
                        raise PortableFault(1, None)
                    value_106 = value_105._value if not value_105._state else value_105.get()
                    value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                    value_108 = fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, value_104, value_107, True)
                    local_t2p_l11_3de17e38ad_42._value = value_108
                    local_t2p_l11_3de17e38ad_42._state = 0
                else:
                    value_109 = local_t2p_l9_48b1474cb7_1
                    value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_109, True)
                    if value_110:
                        value_111 = local_t2p_l8_73d7c64049_0
                        if value_111 is None:
                            raise PortableFault(1, None)
                        value_112 = value_111._value if not value_111._state else value_111.get()
                        value_113 = (value_112._fields[1].get() if value_112._addressed & (1 << 1) else value_112._fields[1])
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113._value if not value_113._state else value_113.get()
                        value_115 = (value_114._fields[0].get() if value_114._addressed & (1 << 0) else value_114._fields[0])
                        def value_116():
                            def invoke():
                                return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134(state)
                            def clone():
                                return value_116()
                            return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134), (state, ))
                        value_117 = value_116()
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_118 = value_115.invoke(value_117)
                        local_t2p_l11_3de17e38ad_42._value = value_118
                        local_t2p_l11_3de17e38ad_42._state = 0
                    else:
                        value_119 = local_t2p_l9_48b1474cb7_1
                        if value_119.tag != 7:
                            raise PortableFault(1, None)
                        value_120 = (value_119._payload[0] if type(value_119._payload) is tuple else value_119._payload[0].get())
                        if value_120 is None:
                            raise PortableFault(1, None)
                        value_121 = value_120._value if not value_120._state else value_120.get()
                        value_122 = (value_121._fields[6].get() if value_121._addressed & (1 << 6) else value_121._fields[6])
                        value_123 = _storage._read_tag_f170232bf178d6(value_122, None)
                        value_124 = value_123 == 0
                        if value_124:
                            value_125 = local_t2p_l8_73d7c64049_0
                            if value_125 is None:
                                raise PortableFault(1, None)
                            value_126 = value_125._value if not value_125._state else value_125.get()
                            value_127 = (value_126._fields[1].get() if value_126._addressed & (1 << 1) else value_126._fields[1])
                            if value_127 is None:
                                raise PortableFault(1, None)
                            value_128 = value_127._value if not value_127._state else value_127.get()
                            value_129 = (value_128._fields[0].get() if value_128._addressed & (1 << 0) else value_128._fields[0])
                            def value_130():
                                def invoke():
                                    return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70(state)
                                def clone():
                                    return value_130()
                                return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70), (state, ))
                            value_131 = value_130()
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_132 = value_129.invoke(value_131)
                            local_t2p_l11_3de17e38ad_42._value = value_132
                            local_t2p_l11_3de17e38ad_42._state = 0
                        else:
                            value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: contextBridge native object transport is not qualified", True)
                            return value_133
        value_134 = local_t2p_l8_73d7c64049_0
        if value_134 is None:
            raise PortableFault(1, None)
        value_135 = value_134._value if not value_134._state else value_134.get()
        value_136 = (value_135._fields[2].get() if value_135._addressed & (1 << 2) else value_135._fields[2])
        if value_136 is None:
            raise PortableFault(1, None)
        value_137 = value_136._value if not value_136._state else value_136.get()
        value_138 = local_t2p_l9_48b1474cb7_1
        value_139 = value_137.capacity
        try:
            value_137.cells.append(_Cell(value_138))
            value_140 = len(value_137.cells)
            value_137.capacity = value_139 if value_140 <= value_139 else max(value_140, max(1, value_139 * 2))
            if value_137.capacity != value_139:
                value_137.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_141 = local_t2p_l8_73d7c64049_0
        if value_141 is None:
            raise PortableFault(1, None)
        value_142 = value_141._value if not value_141._state else value_141.get()
        value_143 = (value_142._fields[3].get() if value_142._addressed & (1 << 3) else value_142._fields[3])
        if value_143 is None:
            raise PortableFault(1, None)
        value_144 = value_143._value if not value_143._state else value_143.get()
        value_145 = local_t2p_l11_3de17e38ad_42._value if not local_t2p_l11_3de17e38ad_42._state else local_t2p_l11_3de17e38ad_42.get()
        value_146 = value_144.capacity
        try:
            value_144.cells.append(_Cell(value_145))
            value_147 = len(value_144.cells)
            value_144.capacity = value_146 if value_147 <= value_146 else max(value_147, max(1, value_146 * 2))
            if value_144.capacity != value_146:
                value_144.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_148 = local_t2p_l9_48b1474cb7_1
        value_149 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_148, True)
        if value_149:
            value_150 = local_t2p_l9_48b1474cb7_1
            value_151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_150, True)
            local_t2p_l13_7c5e0b83ce_151 = value_151
            local_t2p_l14_1e0578a88a_152 = 0.0
            while True:
                value_154 = local_t2p_l14_1e0578a88a_152
                value_155 = local_t2p_l13_7c5e0b83ce_151
                value_156 = value_154 < value_155
                value_157 = value_156
                if not value_157:
                    break
                try:
                    value_158 = local_t2p_l11_3de17e38ad_42._value if not local_t2p_l11_3de17e38ad_42._state else local_t2p_l11_3de17e38ad_42.get()
                    value_159 = local_t2p_l14_1e0578a88a_152
                    local_t2p_l15_c11a0aeb31_159 = value_159
                    value_161 = local_t2p_l15_c11a0aeb31_159
                    value_162 = value_161 == 0.0
                    if value_162:
                        value_163 = "0"
                    else:
                        value_164 = local_t2p_l15_c11a0aeb31_159
                        value_165 = _t2p_float_text(value_164, 64, "Decimal")
                        value_163 = value_165
                    value_166 = value_163
                    value_167 = "" + value_166
                    value_168 = local_t2p_l8_73d7c64049_0
                    value_169 = local_t2p_l9_48b1474cb7_1
                    value_170 = local_t2p_l14_1e0578a88a_152
                    local_t2p_l16_0ee134e0ea_170 = value_170
                    value_172 = local_t2p_l16_0ee134e0ea_170
                    value_173 = value_172 == 0.0
                    if value_173:
                        value_174 = "0"
                    else:
                        value_175 = local_t2p_l16_0ee134e0ea_170
                        value_176 = _t2p_float_text(value_175, 64, "Decimal")
                        value_174 = value_176
                    value_177 = value_174
                    value_178 = "" + value_177
                    value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_169, value_178, True)
                    value_180 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_168, value_179, True)
                    value_181 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_158, value_167, value_180, True)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_182 = local_t2p_l14_1e0578a88a_152
                    value_183 = value_182 + 1.0
                    local_t2p_l14_1e0578a88a_152 = value_183
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            value_184 = local_t2p_l9_48b1474cb7_1
            value_185 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_184, True)
            value_186 = not (value_185)
            value_187 = value_186
            if value_186:
                value_188 = local_t2p_l9_48b1474cb7_1
                if value_188.tag != 7:
                    raise PortableFault(1, None)
                value_189 = (value_188._payload[0] if type(value_188._payload) is tuple else value_188._payload[0].get())
                if value_189 is None:
                    raise PortableFault(1, None)
                value_190 = value_189._value if not value_189._state else value_189.get()
                value_191 = (value_190._fields[6].get() if value_190._addressed & (1 << 6) else value_190._fields[6])
                value_192 = _storage._read_tag_f170232bf178d6(value_191, None)
                value_193 = value_192 == 0
                value_187 = value_193
            if value_187:
                value_194 = local_t2p_l9_48b1474cb7_1
                value_195 = unit_8bbb157562b1.fn_t2p_rt_core_ts_ownKeys_320396____fcba113154(state, value_194, True)
                local_t2p_l17_abcbcd630c_195 = value_195
                local_t2p_l18_8601e4b9fd_196 = 0.0
                while True:
                    value_198 = local_t2p_l18_8601e4b9fd_196
                    value_199 = local_t2p_l17_abcbcd630c_195
                    if value_199 is None:
                        raise PortableFault(1, None)
                    value_200 = value_199._value if not value_199._state else value_199.get()
                    value_201 = len(value_200.cells)
                    value_202 = int(value_201) & ((1 << 64) - 1)
                    value_203 = float(value_202)
                    value_204 = value_198 < value_203
                    value_205 = value_204
                    if not value_205:
                        break
                    try:
                        value_206 = local_t2p_l11_3de17e38ad_42._value if not local_t2p_l11_3de17e38ad_42._state else local_t2p_l11_3de17e38ad_42.get()
                        value_207 = local_t2p_l17_abcbcd630c_195
                        if value_207 is None:
                            raise PortableFault(1, None)
                        value_208 = value_207._value if not value_207._state else value_207.get()
                        value_209 = local_t2p_l18_8601e4b9fd_196
                        value_210 = value_209
                        if math.isnan(value_210):
                            value_210 = 0
                        elif math.isinf(value_210):
                            value_210 = ((1 << 64) - 1) if value_210 > 0 else 0
                        else:
                            value_210 = int(value_210)
                        value_211 = int(value_210) & ((1 << 64) - 1)
                        if value_211 < 0 or value_211 >= len(value_208.cells):
                            raise PortableFault(1, None)
                        value_212 = value_208.cells[value_211]
                        value_212 = value_212._value if not value_212._state else value_212.get()
                        value_213 = local_t2p_l8_73d7c64049_0
                        value_214 = local_t2p_l9_48b1474cb7_1
                        value_215 = local_t2p_l17_abcbcd630c_195
                        if value_215 is None:
                            raise PortableFault(1, None)
                        value_216 = value_215._value if not value_215._state else value_215.get()
                        value_217 = local_t2p_l18_8601e4b9fd_196
                        value_218 = value_217
                        if math.isnan(value_218):
                            value_218 = 0
                        elif math.isinf(value_218):
                            value_218 = ((1 << 64) - 1) if value_218 > 0 else 0
                        else:
                            value_218 = int(value_218)
                        value_219 = int(value_218) & ((1 << 64) - 1)
                        if value_219 < 0 or value_219 >= len(value_216.cells):
                            raise PortableFault(1, None)
                        value_220 = value_216.cells[value_219]
                        value_220 = value_220._value if not value_220._state else value_220.get()
                        value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_214, value_220, True)
                        value_222 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_213, value_221, True)
                        value_223 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_206, value_212, value_222, True)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_224 = local_t2p_l18_8601e4b9fd_196
                        value_225 = value_224 + 1.0
                        local_t2p_l18_8601e4b9fd_196 = value_225
                    except _Continue:
                        continue
                    except _Break:
                        break
            else:
                pass
        value_226 = local_t2p_l11_3de17e38ad_42._value if not local_t2p_l11_3de17e38ad_42._state else local_t2p_l11_3de17e38ad_42.get()
        return value_226
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_context_bridge_ts_jsBridgeCopy_33_ff5e537561(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_jsBridgeCopy_33_ff5e537561"
    if not _by_value:
        local_t2p_l19_4c1a73dcb3_0 = local_t2p_l19_4c1a73dcb3_0._value if not local_t2p_l19_4c1a73dcb3_0._state else local_t2p_l19_4c1a73dcb3_0.get()
        local_t2p_l20_414de710bd_1 = local_t2p_l20_414de710bd_1._value if not local_t2p_l20_414de710bd_1._state else local_t2p_l20_414de710bd_1.get()
        local_t2p_l21_5df930dc86_2 = local_t2p_l21_5df930dc86_2._value if not local_t2p_l21_5df930dc86_2._state else local_t2p_l21_5df930dc86_2.get()
    try:
        value_4 = local_t2p_l20_414de710bd_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        value_7 = local_t2p_l19_4c1a73dcb3_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l20_414de710bd_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l21_5df930dc86_2
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1, capture2):
            def invoke():
                return fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512(state, capture0, capture1, capture2)
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                value_19 = capture2._value if not capture2._state else capture2.get()
                value_20 = _Cell(value_19)
                return value_13(value_16, value_18, value_20)
            return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512), (state, capture0, capture1, capture2,))
        value_21 = value_13(value_8, value_10, value_12)
        if value_6 is None:
            raise PortableFault(1, None)
        value_22 = value_6.invoke(value_21)
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3 = False
def fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, local_t2p_l25_e68f9c066f_3, local_t2p_l26_3953cfda15_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
        local_t2p_l24_80c640f929_2 = local_t2p_l24_80c640f929_2._value if not local_t2p_l24_80c640f929_2._state else local_t2p_l24_80c640f929_2.get()
        local_t2p_l25_e68f9c066f_3 = local_t2p_l25_e68f9c066f_3._value if not local_t2p_l25_e68f9c066f_3._state else local_t2p_l25_e68f9c066f_3.get()
        local_t2p_l26_3953cfda15_4 = local_t2p_l26_3953cfda15_4._value if not local_t2p_l26_3953cfda15_4._state else local_t2p_l26_3953cfda15_4.get()
    global _linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3 = True
    try:
        value_6 = local_t2p_l22_ac72df1520_0
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: contextBridge needs its selected main-world object", True)
            raise _Return(None)
        else:
            pass
        value_10 = local_t2p_l22_ac72df1520_0
        value_11 = local_t2p_l23_70c7383ef8_1
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_10, value_11, True)
        if value_12:
            value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_13, "Cannot bind an API on top of an existing property on the window object", True)
            raise _Thrown("_exception_e18b50ad06c684", value_14, True)
        else:
            pass
        value_15 = local_t2p_l25_e68f9c066f_3
        value_16 = local_t2p_l26_3953cfda15_4
        value_17 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_15, value_16, True)
        local_t2p_l27_bbe1d21ecf_17 = value_17
        value_19 = local_t2p_l25_e68f9c066f_3
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
        value_22 = local_t2p_l24_80c640f929_2
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l27_bbe1d21ecf_17
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1):
            def invoke():
                return fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e(state, capture0, capture1)
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                value_30 = capture1._value if not capture1._state else capture1.get()
                value_31 = _Cell(value_30)
                return value_26(value_29, value_31)
            return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e), (state, capture0, capture1,))
        value_32 = value_26(value_23, value_25)
        if value_21 is None:
            raise PortableFault(1, None)
        value_33 = value_21.invoke(value_32)
        local_t2p_l28_fa5f01525c_33 = value_33
        value_35 = local_t2p_l27_bbe1d21ecf_17
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = len(value_38.cells)
        value_40 = int(value_39) & ((1 << 64) - 1)
        value_41 = float(value_40)
        value_42 = value_41 - 1.0
        local_t2p_l29_4c5d1997b2_42 = value_42
        while True:
            value_44 = local_t2p_l29_4c5d1997b2_42
            value_45 = value_44 >= 0.0
            value_46 = value_45
            if not value_46:
                break
            try:
                value_47 = local_t2p_l27_bbe1d21ecf_17
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = (value_48._fields[3].get() if value_48._addressed & (1 << 3) else value_48._fields[3])
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = local_t2p_l29_4c5d1997b2_42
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
                value_54 = value_50.cells[value_53]
                value_54 = value_54._value if not value_54._state else value_54.get()
                value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8(state, value_54, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_56 = local_t2p_l29_4c5d1997b2_42
                value_57 = value_56 - 1.0
                local_t2p_l29_4c5d1997b2_42 = value_57
            except _Continue:
                continue
            except _Break:
                break
        value_58 = local_t2p_l22_ac72df1520_0
        if value_58.tag != 7:
            raise PortableFault(1, None)
        value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
        value_60 = local_t2p_l23_70c7383ef8_1
        value_61 = local_t2p_l28_fa5f01525c_33
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_59, value_60, value_61, True, False, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26(state, local_t2p_l30_f4b3324412_0, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26, unit_4d89f1d7a209, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26 = True
    try:
        value_2 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
        value_3 = local_t2p_l30_f4b3324412_0
        value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_2, value_3, True)
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765 = True
    try:
        value_3 = local_t2p_l31_c45a39a612_0
        value_4 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_5 = local_t2p_l32_adacdc6612_1
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_3, value_4, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
    try:
        value_3 = local_t2p_l33_2273933e52_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l33_2273933e52_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_5, value_8, True)
        value_10 = local_t2p_l34_ff37ecc8ca_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
        local_t2p_l36_817f2a98e4_1 = local_t2p_l36_817f2a98e4_1._value if not local_t2p_l36_817f2a98e4_1._state else local_t2p_l36_817f2a98e4_1.get()
        local_t2p_l38_1ba6fabe56_3 = local_t2p_l38_1ba6fabe56_3._value if not local_t2p_l38_1ba6fabe56_3._state else local_t2p_l38_1ba6fabe56_3.get()
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48 = True
    try:
        value_5 = local_t2p_l35_b2aa569bbd_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        value_8 = local_t2p_l35_b2aa569bbd_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        value_11 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_7, value_10, True)
        local_t2p_l39_f5e4bdac94_11 = value_11
        value_13 = _Vector([], 0)
        local_t2p_l40_8779ef86a9_13 = _Cell(value_13)
        value_15 = local_t2p_l40_8779ef86a9_13
        value_16 = value_15
        local_t2p_l41_2e65edf862_16 = value_16
        local_t2p_l42_cf6373f4d7_17 = 0.0
        while True:
            value_19 = local_t2p_l42_cf6373f4d7_17
            value_20 = local_t2p_l38_1ba6fabe56_3
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_19 < value_24
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = local_t2p_l41_2e65edf862_16
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l39_f5e4bdac94_11
                value_30 = local_t2p_l38_1ba6fabe56_3
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = local_t2p_l42_cf6373f4d7_17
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
                value_36 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_29, value_35, True)
                value_37 = value_28.capacity
                try:
                    value_28.cells.append(_Cell(value_36))
                    value_38 = len(value_28.cells)
                    value_28.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                    if value_28.capacity != value_37:
                        value_28.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_39 = local_t2p_l42_cf6373f4d7_17
                value_40 = value_39 + 1.0
                local_t2p_l42_cf6373f4d7_17 = value_40
            except _Continue:
                continue
            except _Break:
                break
        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l43_afdf41e8b9_41 = _Cell(value_41)
        value_43 = None
        try:
            try:
                value_45 = local_t2p_l35_b2aa569bbd_0
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                value_50 = local_t2p_l36_817f2a98e4_1
                value_51 = _Cell(value_50)
                value_52 = local_t2p_l41_2e65edf862_16
                value_53 = _Cell(value_52)
                def value_54(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765(state, capture0, capture1)
                    def clone():
                        value_55 = capture0._value if not capture0._state else capture0.get()
                        value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                        value_57 = _Cell(value_56)
                        value_58 = capture1._value if not capture1._state else capture1.get()
                        value_59 = _Cell(value_58)
                        return value_54(value_57, value_59)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765), (state, capture0, capture1,))
                value_60 = value_54(value_51, value_53)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_61 = value_49.invoke(value_60)
                local_t2p_l43_afdf41e8b9_41._value = value_61
                local_t2p_l43_afdf41e8b9_41._state = 0
            except _Thrown as value_44:
                if value_44.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l44_98e87f3811_61 = _Cell(value_44.value)
                    value_63 = local_t2p_l44_98e87f3811_61._value if not local_t2p_l44_98e87f3811_61._state else local_t2p_l44_98e87f3811_61.get()
                    value_64 = local_t2p_l35_b2aa569bbd_0
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                    value_67 = fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, value_63, value_66, True)
                    raise _Thrown("_exception_e18b50ad06c684", value_67, True)
                else:
                    raise
        except BaseException as value_44:
            value_43 = value_44
        if not isinstance(value_43, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_43):
                    pass
            except BaseException as value_44:
                value_43 = value_44
        if value_43 is not None:
            raise value_43
        value_68 = local_t2p_l35_b2aa569bbd_0
        if value_68 is None:
            raise PortableFault(1, None)
        value_69 = value_68._value if not value_68._state else value_68.get()
        value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
        value_73 = local_t2p_l35_b2aa569bbd_0
        value_74 = _Cell(value_73)
        value_75 = local_t2p_l43_afdf41e8b9_41
        value_76 = _Cell(value_75)
        def value_77(capture0, capture1):
            def invoke():
                return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377(state, capture0, capture1)
            def clone():
                value_78 = capture0._value if not capture0._state else capture0.get()
                value_79 = _Cell(value_78)
                value_80 = capture1._value if not capture1._state else capture1.get()
                value_81 = _Cell(value_80)
                return value_77(value_79, value_81)
            return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377), (state, capture0, capture1,))
        value_82 = value_77(value_74, value_76)
        if value_72 is None:
            raise PortableFault(1, None)
        value_83 = value_72.invoke(value_82)
        raise _Return(value_83)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
        local_t2p_l46_1d7e83e9bb_1 = local_t2p_l46_1d7e83e9bb_1._value if not local_t2p_l46_1d7e83e9bb_1._state else local_t2p_l46_1d7e83e9bb_1.get()
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26, unit_232313f05355
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26 = True
    try:
        value_3 = local_t2p_l45_43479e4ff3_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l46_1d7e83e9bb_1
        value_6 = _Cell(value_5)
        def value_7(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _Cell(value_8)
                value_10 = capture1._value if not capture1._state else capture1.get()
                value_11 = _storage._copy_e18b50ad06c684(value_10, True)
                value_12 = _Cell(value_11)
                return value_7(value_9, value_12)
            return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48), (state, capture0, capture1,))
        value_13 = value_7(value_4, value_6)
        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 0.0, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
    try:
        value_3 = local_t2p_l47_e24738c294_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l47_e24738c294_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_5, value_8, True)
        value_10 = local_t2p_l48_6e13c3f6c3_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = 0.0
        if math.isnan(value_12):
            value_12 = 0
        elif math.isinf(value_12):
            value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
        else:
            value_12 = int(value_12)
        value_13 = int(value_12) & ((1 << 64) - 1)
        if value_13 < 0 or value_13 >= len(value_11.cells):
            raise PortableFault(1, None)
        value_14 = value_11.cells[value_13]
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_9, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532"
    if not _by_value:
        local_t2p_l49_dfa465f779_0 = local_t2p_l49_dfa465f779_0._value if not local_t2p_l49_dfa465f779_0._state else local_t2p_l49_dfa465f779_0.get()
        local_t2p_l50_a93244f920_1 = local_t2p_l50_a93244f920_1._value if not local_t2p_l50_a93244f920_1._state else local_t2p_l50_a93244f920_1.get()
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532 = True
    try:
        value_3 = local_t2p_l49_dfa465f779_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_7 = local_t2p_l50_a93244f920_1
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_9], 1)
        local_t2p_l51_495981ac44_10 = _Cell(value_10)
        value_12 = local_t2p_l51_495981ac44_10
        value_13 = value_12
        value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_5, value_6, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
        local_t2p_l55_88de113ff7_3 = local_t2p_l55_88de113ff7_3._value if not local_t2p_l55_88de113ff7_3._state else local_t2p_l55_88de113ff7_3.get()
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb = True
    try:
        value_5 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l56_3eec12e389_5 = _Cell(value_5)
        value_7 = None
        try:
            try:
                value_9 = local_t2p_l52_4223434bf1_0
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9._value if not value_9._state else value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                value_14 = local_t2p_l52_4223434bf1_0
                value_15 = _Cell(value_14)
                value_16 = local_t2p_l55_88de113ff7_3
                value_17 = _Cell(value_16)
                def value_18(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433(state, capture0, capture1)
                    def clone():
                        value_19 = capture0._value if not capture0._state else capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1._value if not capture1._state else capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433), (state, capture0, capture1,))
                value_23 = value_18(value_15, value_17)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_24 = value_13.invoke(value_23)
                local_t2p_l56_3eec12e389_5._value = value_24
                local_t2p_l56_3eec12e389_5._state = 0
            except _Thrown as value_8:
                if value_8.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l57_b6d032597d_24 = _Cell(value_8.value)
                    value_26 = local_t2p_l53_5fc9cb59f5_1
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                    value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    value_30 = local_t2p_l57_b6d032597d_24._value if not local_t2p_l57_b6d032597d_24._state else local_t2p_l57_b6d032597d_24.get()
                    value_31 = _Cell(value_30)
                    value_32 = _Vector([value_31], 1)
                    local_t2p_l58_6c79e4146d_32 = _Cell(value_32)
                    value_34 = local_t2p_l58_6c79e4146d_32
                    value_35 = value_34
                    value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_28, value_29, value_35, True)
                    raise _Return(value_36)
                else:
                    raise
        except BaseException as value_8:
            value_7 = value_8
        if not isinstance(value_7, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_7):
                    pass
            except BaseException as value_8:
                value_7 = value_8
        if value_7 is not None:
            raise value_7
        value_37 = local_t2p_l52_4223434bf1_0
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
        value_42 = local_t2p_l53_5fc9cb59f5_1
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l56_3eec12e389_5
        value_45 = _Cell(value_44)
        def value_46(capture0, capture1):
            def invoke():
                return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532(state, capture0, capture1)
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                value_49 = capture1._value if not capture1._state else capture1.get()
                value_50 = _Cell(value_49)
                return value_46(value_48, value_50)
            return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532), (state, capture0, capture1,))
        value_51 = value_46(value_43, value_45)
        if value_41 is None:
            raise PortableFault(1, None)
        value_52 = value_41.invoke(value_51)
        raise _Return(value_52)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
        local_t2p_l60_9f8a8b22eb_1 = local_t2p_l60_9f8a8b22eb_1._value if not local_t2p_l60_9f8a8b22eb_1._state else local_t2p_l60_9f8a8b22eb_1.get()
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72 = True
    try:
        value_3 = local_t2p_l59_1390630493_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_7 = local_t2p_l60_9f8a8b22eb_1
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l61_2f58a2b6a6_9 = _Cell(value_9)
        value_11 = local_t2p_l61_2f58a2b6a6_9
        value_12 = value_11
        value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_5, value_6, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, local_t2p_l65_f9c133897b_3, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34"
    if not _by_value:
        local_t2p_l62_b3013a9588_0 = local_t2p_l62_b3013a9588_0._value if not local_t2p_l62_b3013a9588_0._state else local_t2p_l62_b3013a9588_0.get()
        local_t2p_l63_db453540ac_1 = local_t2p_l63_db453540ac_1._value if not local_t2p_l63_db453540ac_1._state else local_t2p_l63_db453540ac_1.get()
        local_t2p_l65_f9c133897b_3 = local_t2p_l65_f9c133897b_3._value if not local_t2p_l65_f9c133897b_3._state else local_t2p_l65_f9c133897b_3.get()
    try:
        value_5 = local_t2p_l65_f9c133897b_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = 0.0
        if math.isnan(value_7):
            value_7 = 0
        elif math.isinf(value_7):
            value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
        else:
            value_7 = int(value_7)
        value_8 = int(value_7) & ((1 << 64) - 1)
        if value_8 < 0 or value_8 >= len(value_6.cells):
            raise PortableFault(1, None)
        value_9 = value_6.cells[value_8]
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l62_b3013a9588_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
        value_13 = fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, value_9, value_12, True)
        local_t2p_l66_5e235f308e_13 = value_13
        value_15 = local_t2p_l62_b3013a9588_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
        value_20 = local_t2p_l63_db453540ac_1
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l66_5e235f308e_13
        value_23 = _Cell(value_22)
        def value_24(capture0, capture1):
            def invoke():
                return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72(state, capture0, capture1)
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                return value_24(value_26, value_29)
            return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72), (state, capture0, capture1,))
        value_30 = value_24(value_21, value_23)
        if value_19 is None:
            raise PortableFault(1, None)
        value_31 = value_19.invoke(value_30)
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134(state):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134, unit_51fda80c043a
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l67_c324e1f797_1 = _Cell(value_1)
        value_3 = local_t2p_l67_c324e1f797_1
        value_4 = value_3
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70(state):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70, unit_232313f05355
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70 = True
    try:
        value_1 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
        local_t2p_l69_b7c6e616fa_1 = local_t2p_l69_b7c6e616fa_1._value if not local_t2p_l69_b7c6e616fa_1._state else local_t2p_l69_b7c6e616fa_1.get()
        local_t2p_l70_df915044d4_2 = local_t2p_l70_df915044d4_2._value if not local_t2p_l70_df915044d4_2._state else local_t2p_l70_df915044d4_2.get()
    try:
        value_4 = local_t2p_l69_b7c6e616fa_1
        value_5 = local_t2p_l70_df915044d4_2
        value_6 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_4, value_5, True)
        value_7 = local_t2p_l68_7c1e8a52bd_0
        value_8 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_6, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e(state, local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1, _by_value=False):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e"
    if not _by_value:
        local_t2p_l71_410ee583b3_0 = local_t2p_l71_410ee583b3_0._value if not local_t2p_l71_410ee583b3_0._state else local_t2p_l71_410ee583b3_0.get()
        local_t2p_l72_8a8b358134_1 = local_t2p_l72_8a8b358134_1._value if not local_t2p_l72_8a8b358134_1._state else local_t2p_l72_8a8b358134_1.get()
    try:
        value_3 = local_t2p_l72_8a8b358134_1
        value_4 = local_t2p_l71_410ee583b3_0
        value_5 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
