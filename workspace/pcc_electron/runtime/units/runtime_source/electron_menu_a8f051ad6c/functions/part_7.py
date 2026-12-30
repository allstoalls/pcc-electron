# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552 = False
def fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
        local_t2p_l49_dfa465f779_2 = local_t2p_l49_dfa465f779_2._value if not local_t2p_l49_dfa465f779_2._state else local_t2p_l49_dfa465f779_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552, unit_628c875e6a60, unit_76da72ea933b, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552 = True
    try:
        value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
        value_5 = local_t2p_l47_e24738c294_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l48_6e13c3f6c3_1
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l49_dfa465f779_2
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1, capture2):
            def invoke():
                return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3(state, capture0, capture1, capture2)
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                value_15 = capture1._value if not capture1._state else capture1.get()
                value_16 = _Cell(value_15)
                value_17 = capture2._value if not capture2._state else capture2.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                return value_11(value_14, value_16, value_19)
            return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3), (state, capture0, capture1, capture2,))
        value_20 = value_11(value_6, value_8, value_10)
        value_21 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_4, "defineProperty", value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e = False
def fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e(state, local_t2p_l56_3eec12e389_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e, unit_42844f8c6129, unit_51fda80c043a, unit_628c875e6a60, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_c88a2e835aed, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e = True
    try:
        value_2 = local_t2p_l56_3eec12e389_0
        value_3 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_2, True)
        if value_3:
            return None
        else:
            pass
        value_4 = local_t2p_l56_3eec12e389_0
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_4, True)
        value_6 = value_5 != "object"
        if value_6:
            value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "badge must be a MenuItemBadge object", True)
            return None
        else:
            pass
        value_8 = local_t2p_l56_3eec12e389_0
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "type", True)
        local_t2p_l57_b6d032597d_9 = _Cell(value_9)
        value_11 = local_t2p_l57_b6d032597d_9._value if not local_t2p_l57_b6d032597d_9._state else local_t2p_l57_b6d032597d_9.get()
        value_12 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_11, True)
        if value_12:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "none", True)
            local_t2p_l57_b6d032597d_9._value = value_13
            local_t2p_l57_b6d032597d_9._state = 0
        else:
            pass
        value_14 = []
        for value_15 in (
            ("alerts",),
            ("updates",),
            ("new-items",),
            ("none",),
        ):
            value_16 = _Cell(value_15[0])
            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_16)
            value_18 = _Cell(value_17)
            value_14.append(value_18)
        value_19 = _Vector(value_14, 4)
        local_t2p_l58_6c79e4146d_19 = _Cell(value_19)
        value_21 = local_t2p_l58_6c79e4146d_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_22, True)
        local_t2p_l59_1390630493_23 = value_23
        value_25 = local_t2p_l59_1390630493_23
        value_26 = local_t2p_l57_b6d032597d_9
        value_27 = _Cell(value_26)
        def value_28(capture0):
            def invoke():
                return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_82_489232bc14(state, capture0)
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _Cell(value_29)
                return value_28(value_30)
            return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_82_489232bc14, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_82_489232bc14), (state, capture0,))
        value_31 = value_28(value_27)
        value_32 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_25, "includes", value_31, True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        value_34 = not (value_33)
        if value_34:
            value_35 = local_t2p_l57_b6d032597d_9._value if not local_t2p_l57_b6d032597d_9._state else local_t2p_l57_b6d032597d_9.get()
            value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_35, True)
            value_37 = "Invalid badge type '" + value_36
            value_38 = value_37 + "': must be one of alerts, updates, new-items, none"
            value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_38, True)
            return None
        else:
            pass
        value_40 = local_t2p_l57_b6d032597d_9._value if not local_t2p_l57_b6d032597d_9._state else local_t2p_l57_b6d032597d_9.get()
        value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "none", True)
        value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_40, value_41, True)
        if value_42:
            value_43 = local_t2p_l56_3eec12e389_0
            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "content", True)
            value_45 = value_44.tag
            value_46 = value_45 != 4
            if value_46:
                value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "badge.content must be a string when badge.type is 'none'", True)
                return None
            else:
                pass
            value_48 = local_t2p_l56_3eec12e389_0
            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "count", True)
            value_50 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_49, True)
            value_51 = not (value_50)
            if value_51:
                value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "badge.count cannot be used when badge.type is 'none'", True)
            else:
                pass
        else:
            value_53 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4(state)
            value_54 = local_t2p_l56_3eec12e389_0
            value_55 = _Cell(value_54)
            def value_56(capture0):
                def invoke():
                    return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae(state, capture0)
                def clone():
                    value_57 = capture0._value if not capture0._state else capture0.get()
                    value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                    value_59 = _Cell(value_58)
                    return value_56(value_59)
                return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae), (state, capture0,))
            value_60 = value_56(value_55)
            value_61 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_53, "isInteger", value_60, True)
            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
            value_63 = not (value_62)
            value_64 = value_63
            if not value_63:
                value_65 = local_t2p_l56_3eec12e389_0
                value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "count", True)
                value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_66, True)
                value_68 = value_67 < 0.0
                value_64 = value_68
            if value_64:
                value_69 = local_t2p_l57_b6d032597d_9._value if not local_t2p_l57_b6d032597d_9._state else local_t2p_l57_b6d032597d_9.get()
                value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_69, True)
                value_71 = "badge.count must be a non-negative integer when badge.type is '" + value_70
                value_72 = value_71 + "'"
                value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_72, True)
                return None
            else:
                pass
            value_74 = local_t2p_l56_3eec12e389_0
            value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "content", True)
            value_76 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_75, True)
            value_77 = not (value_76)
            if value_77:
                value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "badge.content can only be used when badge.type is 'none'", True)
            else:
                pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1 = False
def fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, local_t2p_l116_1b5eaeac14_0, local_t2p_l117_eddef7ff3e_1, local_t2p_l118_0f6ac37989_2, local_t2p_l119_ee62bc8e3f_3, local_t2p_l120_83e9545801_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1"
    if not _by_value:
        local_t2p_l116_1b5eaeac14_0 = local_t2p_l116_1b5eaeac14_0._value if not local_t2p_l116_1b5eaeac14_0._state else local_t2p_l116_1b5eaeac14_0.get()
        local_t2p_l117_eddef7ff3e_1 = local_t2p_l117_eddef7ff3e_1._value if not local_t2p_l117_eddef7ff3e_1._state else local_t2p_l117_eddef7ff3e_1.get()
        local_t2p_l118_0f6ac37989_2 = local_t2p_l118_0f6ac37989_2._value if not local_t2p_l118_0f6ac37989_2._state else local_t2p_l118_0f6ac37989_2.get()
        local_t2p_l119_ee62bc8e3f_3 = local_t2p_l119_ee62bc8e3f_3._value if not local_t2p_l119_ee62bc8e3f_3._state else local_t2p_l119_ee62bc8e3f_3.get()
        local_t2p_l120_83e9545801_4 = local_t2p_l120_83e9545801_4._value if not local_t2p_l120_83e9545801_4._state else local_t2p_l120_83e9545801_4.get()
    global _linked_fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1, unit_7b3fe7ddb961, unit_b1f6539e7382
    if not _linked_fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        _linked_fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1 = True
    try:
        value_6 = local_t2p_l117_eddef7ff3e_1
        value_7 = local_t2p_l118_0f6ac37989_2
        value_8 = local_t2p_l116_1b5eaeac14_0
        value_9 = local_t2p_l119_ee62bc8e3f_3
        value_10 = local_t2p_l120_83e9545801_4
        value_11 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a(state, value_8, value_9, value_10, True)
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_6, value_7, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5(state, local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1, local_t2p_l195_c327a541d6_2, local_t2p_l196_c7afb23433_3, local_t2p_l197_205f8a75d2_4, local_t2p_l198_da5bf2b888_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5"
    if not _by_value:
        local_t2p_l193_447a231ebb_0 = local_t2p_l193_447a231ebb_0._value if not local_t2p_l193_447a231ebb_0._state else local_t2p_l193_447a231ebb_0.get()
        local_t2p_l194_cfeac37c04_1 = local_t2p_l194_cfeac37c04_1._value if not local_t2p_l194_cfeac37c04_1._state else local_t2p_l194_cfeac37c04_1.get()
        local_t2p_l197_205f8a75d2_4 = local_t2p_l197_205f8a75d2_4._value if not local_t2p_l197_205f8a75d2_4._state else local_t2p_l197_205f8a75d2_4.get()
        local_t2p_l198_da5bf2b888_5 = local_t2p_l198_da5bf2b888_5._value if not local_t2p_l198_da5bf2b888_5._state else local_t2p_l198_da5bf2b888_5.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5 = True
    try:
        value_7 = local_t2p_l193_447a231ebb_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[12].get() if value_8._addressed & (1 << 12) else value_8._fields[12])
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron Menu owner has retired", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l194_cfeac37c04_1
        value_13 = local_t2p_l197_205f8a75d2_4
        value_14 = local_t2p_l198_da5bf2b888_5
        if value_12 is None:
            raise PortableFault(1, None)
        value_15 = value_12.invoke(value_13, value_14)
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02(state, local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02"
    if not _by_value:
        local_t2p_l215_d22d0faa12_0 = local_t2p_l215_d22d0faa12_0._value if not local_t2p_l215_d22d0faa12_0._state else local_t2p_l215_d22d0faa12_0.get()
        local_t2p_l216_8c17a7d239_1 = local_t2p_l216_8c17a7d239_1._value if not local_t2p_l216_8c17a7d239_1._state else local_t2p_l216_8c17a7d239_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02, unit_3d0c4d3b503e, unit_94fcf8ebe408, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02 = True
    try:
        value_3 = local_t2p_l215_d22d0faa12_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l216_8c17a7d239_1
        value_6 = _Cell(value_5)
        value_7 = _Cell("enumerable")
        value_8 = _Cell("writable")
        value_9 = _Cell("value")
        value_10 = _Vector([value_7, value_8, value_9], 3)
        local_t2p_l217_b4ca42f6f8_10 = _Cell(value_10)
        value_12 = local_t2p_l217_b4ca42f6f8_10
        value_13 = value_12
        value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
        value_15 = _Cell(value_14)
        value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l215_d22d0faa12_0
        value_19 = local_t2p_l216_8c17a7d239_1
        value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_18, value_19, True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_15, value_17, value_21], 3)
        local_t2p_l218_d0778f7314_22 = _Cell(value_22)
        value_24 = local_t2p_l218_d0778f7314_22
        value_25 = value_24
        value_26 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_13, value_25, True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_4, value_6, value_27], 3)
        local_t2p_l219_02df5149c4_28 = _Cell(value_28)
        value_30 = local_t2p_l219_02df5149c4_28
        value_31 = value_30
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e(state, local_t2p_l345_3f7dd99a61_0, local_t2p_l346_6915abd1f2_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e"
    if not _by_value:
        local_t2p_l345_3f7dd99a61_0 = local_t2p_l345_3f7dd99a61_0._value if not local_t2p_l345_3f7dd99a61_0._state else local_t2p_l345_3f7dd99a61_0.get()
        local_t2p_l346_6915abd1f2_1 = local_t2p_l346_6915abd1f2_1._value if not local_t2p_l346_6915abd1f2_1._state else local_t2p_l346_6915abd1f2_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e, unit_73e301235121, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e = True
    try:
        value_3 = local_t2p_l346_6915abd1f2_1
        value_4 = local_t2p_l345_3f7dd99a61_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_3, value_6, True)
        if value_7:
            value_9 = local_t2p_l346_6915abd1f2_1
            value_8 = value_9
        else:
            value_10 = local_t2p_l345_3f7dd99a61_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
            value_13 = local_t2p_l346_6915abd1f2_1
            value_14 = _Cell(value_13)
            value_15 = _Vector([value_14], 1)
            local_t2p_l347_8684e3be51_15 = _Cell(value_15)
            value_17 = local_t2p_l347_8684e3be51_15
            value_18 = value_17
            value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_12, value_18, True)
            value_8 = value_19
        value_20 = _Cell(value_8)
        value_21 = _Vector([value_20], 1)
        local_t2p_l348_5ae7dcd2e8_21 = _Cell(value_21)
        value_23 = local_t2p_l348_5ae7dcd2e8_21
        value_24 = value_23
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2(state, local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1, local_t2p_l452_bb5b1c697e_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2"
    if not _by_value:
        local_t2p_l450_ac16e4845a_0 = local_t2p_l450_ac16e4845a_0._value if not local_t2p_l450_ac16e4845a_0._state else local_t2p_l450_ac16e4845a_0.get()
        local_t2p_l451_be64301109_1 = local_t2p_l451_be64301109_1._value if not local_t2p_l451_be64301109_1._state else local_t2p_l451_be64301109_1.get()
        local_t2p_l452_bb5b1c697e_2 = local_t2p_l452_bb5b1c697e_2._value if not local_t2p_l452_bb5b1c697e_2._state else local_t2p_l452_bb5b1c697e_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2, unit_628c875e6a60, unit_c88a2e835aed, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2 = True
    try:
        value_4 = local_t2p_l451_be64301109_1
        value_5 = local_t2p_l450_ac16e4845a_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l452_bb5b1c697e_2
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke():
                return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79(state, capture0, capture1)
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _Cell(value_12)
                return value_9(value_11, value_13)
            return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79), (state, capture0, capture1,))
        value_14 = value_9(value_6, value_8)
        value_15 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_4, "closePopupAt", value_14, True)
        value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
