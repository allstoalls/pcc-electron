# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_array_2987____0a46696450 = False
def fn_t2p_rt_electron_menu_ts_array_2987____0a46696450(state, local_t2p_l7_cf2c831fd4_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_array_2987____0a46696450"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_array_2987____0a46696450, unit_628c875e6a60, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_menu_ts_array_2987____0a46696450:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_menu_ts_array_2987____0a46696450 = True
    try:
        value_2 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
        value_3 = local_t2p_l7_cf2c831fd4_0
        value_4 = _Cell(value_3)
        def value_5(capture0):
            def invoke():
                return fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198(state, capture0)
            def clone():
                value_6 = capture0._value if not capture0._state else capture0.get()
                value_7 = _storage._copy_e18b50ad06c684(value_6, True)
                value_8 = _Cell(value_7)
                return value_5(value_8)
            return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198), (state, capture0,))
        value_9 = value_5(value_4)
        value_10 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_2, "isArray", value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd = False
def fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd"
    if not _by_value:
        local_t2p_l53_5fc9cb59f5_0 = local_t2p_l53_5fc9cb59f5_0._value if not local_t2p_l53_5fc9cb59f5_0._state else local_t2p_l53_5fc9cb59f5_0.get()
        local_t2p_l54_0591951947_1 = local_t2p_l54_0591951947_1._value if not local_t2p_l54_0591951947_1._state else local_t2p_l54_0591951947_1.get()
        local_t2p_l55_88de113ff7_2 = local_t2p_l55_88de113ff7_2._value if not local_t2p_l55_88de113ff7_2._state else local_t2p_l55_88de113ff7_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd, unit_48c1dcfe8c6f, unit_628c875e6a60, unit_c2a8bed8a9b9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd = True
    try:
        value_4 = local_t2p_l53_5fc9cb59f5_0
        value_5 = local_t2p_l54_0591951947_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l55_88de113ff7_2
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke():
                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea(state, capture0, capture1)
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _storage._copy_e18b50ad06c684(value_10, True)
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                return value_9(value_12, value_15)
            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea), (state, capture0, capture1,))
        value_16 = value_9(value_6, value_8)
        value_17 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_4, "overrideProperty", value_16, True)
        value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
        value_19 = local_t2p_l53_5fc9cb59f5_0
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l54_0591951947_1
        value_22 = _Cell(value_21)
        def value_23(capture0, capture1):
            def invoke():
                return unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02(state, capture0, capture1)
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                return value_23(value_26, value_29)
            return _Function(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02, invoke, clone, state._function_code(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02), (state, capture0, capture1,))
        value_30 = value_23(value_20, value_22)
        value_31 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_18, "defineProperty", value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42 = False
def fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42(state, local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1, local_t2p_l106_ce297db04e_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42"
    if not _by_value:
        local_t2p_l104_7e36effbcb_0 = local_t2p_l104_7e36effbcb_0._value if not local_t2p_l104_7e36effbcb_0._state else local_t2p_l104_7e36effbcb_0.get()
        local_t2p_l105_94afa48e74_1 = local_t2p_l105_94afa48e74_1._value if not local_t2p_l105_94afa48e74_1._state else local_t2p_l105_94afa48e74_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42, unit_232313f05355, unit_5a475095fe6b, unit_5ef36eae3f83, unit_628c875e6a60, unit_6d494b0c8e2e, unit_76da72ea933b, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_2 as unit_5ef36eae3f83
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42 = True
    try:
        value_4 = local_t2p_l106_ce297db04e_2._value if not local_t2p_l106_ce297db04e_2._state else local_t2p_l106_ce297db04e_2.get()
        value_5 = value_4.tag
        value_6 = value_5 == 0
        if value_6:
            value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l106_ce297db04e_2._value = value_7
            local_t2p_l106_ce297db04e_2._state = 0
        else:
            pass
        value_8 = local_t2p_l106_ce297db04e_2._value if not local_t2p_l106_ce297db04e_2._state else local_t2p_l106_ce297db04e_2.get()
        value_9 = value_8.tag
        value_10 = value_9 != 7
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l106_ce297db04e_2._value if not local_t2p_l106_ce297db04e_2._state else local_t2p_l106_ce297db04e_2.get()
            value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_12, True)
            value_14 = value_13 != "object"
            value_11 = value_14
        if value_11:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Options must be an object", True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l106_ce297db04e_2._value if not local_t2p_l106_ce297db04e_2._state else local_t2p_l106_ce297db04e_2.get()
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "window", True)
        local_t2p_l107_4e12ac27c8_17 = _Cell(value_17)
        value_19 = local_t2p_l106_ce297db04e_2._value if not local_t2p_l106_ce297db04e_2._state else local_t2p_l106_ce297db04e_2.get()
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "x", True)
        local_t2p_l108_d9cd7b3475_20 = _Cell(value_20)
        value_22 = local_t2p_l106_ce297db04e_2._value if not local_t2p_l106_ce297db04e_2._state else local_t2p_l106_ce297db04e_2.get()
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "y", True)
        local_t2p_l109_9cb708f1bd_23 = _Cell(value_23)
        value_25 = local_t2p_l106_ce297db04e_2._value if not local_t2p_l106_ce297db04e_2._state else local_t2p_l106_ce297db04e_2.get()
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "positioningItem", True)
        local_t2p_l110_ea352cdc7a_26 = _Cell(value_26)
        value_28 = local_t2p_l106_ce297db04e_2._value if not local_t2p_l106_ce297db04e_2._state else local_t2p_l106_ce297db04e_2.get()
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "sourceType", True)
        local_t2p_l111_90fcc95819_29 = _Cell(value_29)
        value_31 = local_t2p_l106_ce297db04e_2._value if not local_t2p_l106_ce297db04e_2._state else local_t2p_l106_ce297db04e_2.get()
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "callback", True)
        local_t2p_l112_d2555c70f0_32 = _Cell(value_32)
        value_34 = local_t2p_l112_d2555c70f0_32._value if not local_t2p_l112_d2555c70f0_32._state else local_t2p_l112_d2555c70f0_32.get()
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        value_36 = not (value_35)
        value_37 = value_36
        if not value_36:
            value_38 = local_t2p_l112_d2555c70f0_32._value if not local_t2p_l112_d2555c70f0_32._state else local_t2p_l112_d2555c70f0_32.get()
            value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_38, True)
            value_40 = value_39 != "function"
            value_37 = value_40
        if value_37:
            def value_41():
                def invoke(argument0, argument1):
                    return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_41()
                return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020), (state, ))
            value_42 = value_41()
            value_43 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, "a", 0.0, "()=>{}", value_42, True)
            local_t2p_l112_d2555c70f0_32._value = value_43
            local_t2p_l112_d2555c70f0_32._state = 0
        else:
            pass
        value_44 = local_t2p_l108_d9cd7b3475_20._value if not local_t2p_l108_d9cd7b3475_20._state else local_t2p_l108_d9cd7b3475_20.get()
        value_45 = value_44.tag
        value_46 = value_45 != 3
        if value_46:
            value_47 = -(1.0)
            value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_47, True)
            local_t2p_l108_d9cd7b3475_20._value = value_48
            local_t2p_l108_d9cd7b3475_20._state = 0
        else:
            pass
        value_49 = local_t2p_l109_9cb708f1bd_23._value if not local_t2p_l109_9cb708f1bd_23._state else local_t2p_l109_9cb708f1bd_23.get()
        value_50 = value_49.tag
        value_51 = value_50 != 3
        if value_51:
            value_52 = -(1.0)
            value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_52, True)
            local_t2p_l109_9cb708f1bd_23._value = value_53
            local_t2p_l109_9cb708f1bd_23._state = 0
        else:
            pass
        value_54 = local_t2p_l110_ea352cdc7a_26._value if not local_t2p_l110_ea352cdc7a_26._state else local_t2p_l110_ea352cdc7a_26.get()
        value_55 = value_54.tag
        value_56 = value_55 != 3
        if value_56:
            value_57 = -(1.0)
            value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_57, True)
            local_t2p_l110_ea352cdc7a_26._value = value_58
            local_t2p_l110_ea352cdc7a_26._state = 0
        else:
            pass
        value_59 = local_t2p_l111_90fcc95819_29._value if not local_t2p_l111_90fcc95819_29._state else local_t2p_l111_90fcc95819_29.get()
        value_60 = value_59.tag
        value_61 = value_60 != 4
        value_62 = value_61
        if not value_61:
            value_63 = local_t2p_l111_90fcc95819_29._value if not local_t2p_l111_90fcc95819_29._state else local_t2p_l111_90fcc95819_29.get()
            value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
            value_65 = not (value_64)
            value_62 = value_65
        if value_62:
            value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "mouse", True)
            local_t2p_l111_90fcc95819_29._value = value_66
            local_t2p_l111_90fcc95819_29._state = 0
        else:
            pass
        value_67 = local_t2p_l104_7e36effbcb_0
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = (value_68._fields[4].get() if value_68._addressed & (1 << 4) else value_68._fields[4])
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
        if value_71 is None:
            raise PortableFault(1, None)
        value_72 = value_71.invoke()
        local_t2p_l113_2af19f2002_72 = value_72
        value_74 = local_t2p_l113_2af19f2002_72
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_74, True)
        value_76 = not (value_75)
        value_77 = value_76
        if not value_76:
            value_78 = local_t2p_l113_2af19f2002_72
            value_79 = local_t2p_l107_4e12ac27c8_17
            value_80 = _Cell(value_79)
            def value_81(capture0):
                def invoke():
                    return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe(state, capture0)
                def clone():
                    value_82 = capture0._value if not capture0._state else capture0.get()
                    value_83 = _Cell(value_82)
                    return value_81(value_83)
                return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe), (state, capture0,))
            value_84 = value_81(value_80)
            value_85 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_78, "includes", value_84, True)
            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
            value_87 = not (value_86)
            value_77 = value_87
        if value_77:
            value_88 = local_t2p_l104_7e36effbcb_0
            if value_88 is None:
                raise PortableFault(1, None)
            value_89 = value_88._value if not value_88._state else value_88.get()
            value_90 = (value_89._fields[4].get() if value_89._addressed & (1 << 4) else value_89._fields[4])
            if value_90 is None:
                raise PortableFault(1, None)
            value_91 = value_90._value if not value_90._state else value_90.get()
            value_92 = (value_91._fields[3].get() if value_91._addressed & (1 << 3) else value_91._fields[3])
            if value_92 is None:
                raise PortableFault(1, None)
            value_93 = value_92.invoke()
            local_t2p_l107_4e12ac27c8_17._value = value_93
            local_t2p_l107_4e12ac27c8_17._state = 0
            value_94 = local_t2p_l107_4e12ac27c8_17._value if not local_t2p_l107_4e12ac27c8_17._state else local_t2p_l107_4e12ac27c8_17.get()
            value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_94, True)
            value_96 = not (value_95)
            value_97 = value_96
            if value_96:
                value_98 = local_t2p_l113_2af19f2002_72
                value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_98, True)
                value_97 = value_99
            value_100 = value_97
            if value_97:
                value_101 = local_t2p_l113_2af19f2002_72
                value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "length", True)
                value_103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_102, True)
                value_104 = value_103 > 0.0
                value_100 = value_104
            if value_100:
                value_105 = local_t2p_l113_2af19f2002_72
                value_106 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_105, 0.0, True)
                local_t2p_l107_4e12ac27c8_17._value = value_106
                local_t2p_l107_4e12ac27c8_17._state = 0
            else:
                pass
            value_107 = local_t2p_l107_4e12ac27c8_17._value if not local_t2p_l107_4e12ac27c8_17._state else local_t2p_l107_4e12ac27c8_17.get()
            value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_107, True)
            value_109 = not (value_108)
            if value_109:
                value_110 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, "Cannot open Menu without a BaseWindow present", True)
                return value_110
            else:
                pass
        else:
            pass
        value_111 = local_t2p_l105_94afa48e74_1
        value_112 = local_t2p_l106_ce297db04e_2
        value_113 = _Cell(value_112)
        value_114 = local_t2p_l107_4e12ac27c8_17
        value_115 = _Cell(value_114)
        value_116 = local_t2p_l108_d9cd7b3475_20
        value_117 = _Cell(value_116)
        value_118 = local_t2p_l109_9cb708f1bd_23
        value_119 = _Cell(value_118)
        value_120 = local_t2p_l110_ea352cdc7a_26
        value_121 = _Cell(value_120)
        value_122 = local_t2p_l111_90fcc95819_29
        value_123 = _Cell(value_122)
        value_124 = local_t2p_l112_d2555c70f0_32
        value_125 = _Cell(value_124)
        def value_126(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke():
                return unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6)
            def clone():
                value_127 = capture0._value if not capture0._state else capture0.get()
                value_128 = _Cell(value_127)
                value_129 = capture1._value if not capture1._state else capture1.get()
                value_130 = _Cell(value_129)
                value_131 = capture2._value if not capture2._state else capture2.get()
                value_132 = _Cell(value_131)
                value_133 = capture3._value if not capture3._state else capture3.get()
                value_134 = _Cell(value_133)
                value_135 = capture4._value if not capture4._state else capture4.get()
                value_136 = _Cell(value_135)
                value_137 = capture5._value if not capture5._state else capture5.get()
                value_138 = _Cell(value_137)
                value_139 = capture6._value if not capture6._state else capture6.get()
                value_140 = _Cell(value_139)
                return value_126(value_128, value_130, value_132, value_134, value_136, value_138, value_140)
            return _Function(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1, invoke, clone, state._function_code(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_141 = value_126(value_113, value_115, value_117, value_119, value_121, value_123, value_125)
        value_142 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_111, "popupAt", value_141, True)
        value_143 = [_Cell(item) for item in ("browserWindow", "x", "y", "position",)]
        value_144 = _Vector(value_143, 4)
        local_t2p_l114_c1b047f1d0_144 = _Cell(value_144)
        value_146 = local_t2p_l114_c1b047f1d0_144
        value_147 = value_146
        value_148 = local_t2p_l107_4e12ac27c8_17._value if not local_t2p_l107_4e12ac27c8_17._state else local_t2p_l107_4e12ac27c8_17.get()
        value_149 = _Cell(value_148)
        value_150 = local_t2p_l108_d9cd7b3475_20._value if not local_t2p_l108_d9cd7b3475_20._state else local_t2p_l108_d9cd7b3475_20.get()
        value_151 = _Cell(value_150)
        value_152 = local_t2p_l109_9cb708f1bd_23._value if not local_t2p_l109_9cb708f1bd_23._state else local_t2p_l109_9cb708f1bd_23.get()
        value_153 = _Cell(value_152)
        value_154 = local_t2p_l110_ea352cdc7a_26._value if not local_t2p_l110_ea352cdc7a_26._state else local_t2p_l110_ea352cdc7a_26.get()
        value_155 = _Cell(value_154)
        value_156 = _Vector([value_149, value_151, value_153, value_155], 4)
        local_t2p_l115_7d3eede67d_156 = _Cell(value_156)
        value_158 = local_t2p_l115_7d3eede67d_156
        value_159 = value_158
        value_160 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_147, value_159, True)
        return value_160
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e(state, local_t2p_l181_d33c509333_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e = True
    try:
        value_2 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198(state, local_t2p_l186_9ff616a9ae_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198"
    if not _by_value:
        local_t2p_l186_9ff616a9ae_0 = local_t2p_l186_9ff616a9ae_0._value if not local_t2p_l186_9ff616a9ae_0._state else local_t2p_l186_9ff616a9ae_0.get()
    try:
        value_2 = local_t2p_l186_9ff616a9ae_0
        value_3 = _Cell(value_2)
        value_4 = _Vector([value_3], 1)
        local_t2p_l187_a8ac76b31e_4 = _Cell(value_4)
        value_6 = local_t2p_l187_a8ac76b31e_4
        value_7 = value_6
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b"
    if not _by_value:
        local_t2p_l227_2d4d13c241_0 = local_t2p_l227_2d4d13c241_0._value if not local_t2p_l227_2d4d13c241_0._state else local_t2p_l227_2d4d13c241_0.get()
        local_t2p_l228_6a7fb1bc94_1 = local_t2p_l228_6a7fb1bc94_1._value if not local_t2p_l228_6a7fb1bc94_1._state else local_t2p_l228_6a7fb1bc94_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b, unit_a3f5c78ce292, unit_b1f6539e7382, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "type", True)
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l227_2d4d13c241_0
        value_6 = local_t2p_l228_6a7fb1bc94_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "role", True)
        value_8 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119(state, value_5, value_7, True)
        if value_8:
            value_9 = "checkbox"
        else:
            value_9 = "normal"
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_9, True)
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_4, value_11], 2)
        local_t2p_l229_5aaa784563_12 = _Cell(value_12)
        value_14 = local_t2p_l229_5aaa784563_12
        value_15 = value_14
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da = True
    try:
        value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "icon", True)
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l235_26c22d455c_3 = _Cell(value_3)
        value_5 = local_t2p_l235_26c22d455c_3
        value_6 = value_5
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be(state, local_t2p_l289_4cb4af9464_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be"
    if not _by_value:
        local_t2p_l289_4cb4af9464_0 = local_t2p_l289_4cb4af9464_0._value if not local_t2p_l289_4cb4af9464_0._state else local_t2p_l289_4cb4af9464_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be = True
    try:
        value_2 = local_t2p_l289_4cb4af9464_0
        value_3 = _Cell(value_2)
        value_4 = local_t2p_l289_4cb4af9464_0
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "checked", True)
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_3, value_6], 2)
        local_t2p_l290_3751000242_7 = _Cell(value_7)
        value_9 = local_t2p_l290_3751000242_7
        value_10 = value_9
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4(state, local_t2p_l349_5e2d6d5316_0, local_t2p_l350_8dda48208b_1, local_t2p_l351_b2d5fd1391_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4"
    if not _by_value:
        local_t2p_l349_5e2d6d5316_0 = local_t2p_l349_5e2d6d5316_0._value if not local_t2p_l349_5e2d6d5316_0._state else local_t2p_l349_5e2d6d5316_0.get()
        local_t2p_l350_8dda48208b_1 = local_t2p_l350_8dda48208b_1._value if not local_t2p_l350_8dda48208b_1._state else local_t2p_l350_8dda48208b_1.get()
        local_t2p_l351_b2d5fd1391_2 = local_t2p_l351_b2d5fd1391_2._value if not local_t2p_l351_b2d5fd1391_2._state else local_t2p_l351_b2d5fd1391_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4, unit_628c875e6a60, unit_c2a8bed8a9b9
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4 = True
    try:
        value_4 = local_t2p_l350_8dda48208b_1
        value_5 = local_t2p_l349_5e2d6d5316_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l351_b2d5fd1391_2
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke():
                return unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e(state, capture0, capture1)
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                return value_9(value_11, value_14)
            return _Function(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e, invoke, clone, state._function_code(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e), (state, capture0, capture1,))
        value_15 = value_9(value_6, value_8)
        value_16 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_4, "append", value_15, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l364_986e6144f4_1 = _Cell(value_1)
        value_3 = local_t2p_l364_986e6144f4_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece(state, local_t2p_l453_89415d9cf4_0, local_t2p_l454_5c168e2a85_1, local_t2p_l455_0676711305_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece"
    if not _by_value:
        local_t2p_l453_89415d9cf4_0 = local_t2p_l453_89415d9cf4_0._value if not local_t2p_l453_89415d9cf4_0._state else local_t2p_l453_89415d9cf4_0.get()
        local_t2p_l454_5c168e2a85_1 = local_t2p_l454_5c168e2a85_1._value if not local_t2p_l454_5c168e2a85_1._state else local_t2p_l454_5c168e2a85_1.get()
        local_t2p_l455_0676711305_2 = local_t2p_l455_0676711305_2._value if not local_t2p_l455_0676711305_2._state else local_t2p_l455_0676711305_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece = True
    try:
        value_4 = local_t2p_l454_5c168e2a85_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l455_0676711305_2
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l453_89415d9cf4_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[4].get() if value_10._addressed & (1 << 4) else value_10._fields[4])
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13.invoke()
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_6, value_8, value_15], 3)
        local_t2p_l456_b9221b7e47_16 = _Cell(value_16)
        value_18 = local_t2p_l456_b9221b7e47_16
        value_19 = value_18
        return value_19
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l469_aa49a37ac2_1 = _Cell(value_1)
        value_3 = local_t2p_l469_aa49a37ac2_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
