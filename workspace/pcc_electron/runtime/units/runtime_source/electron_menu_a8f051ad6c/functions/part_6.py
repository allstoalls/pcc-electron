# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506 = False
def fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506, unit_3d0c4d3b503e, unit_6d494b0c8e2e, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506 = True
    try:
        value_3 = local_t2p_l30_f4b3324412_0
        value_4 = local_t2p_l31_c45a39a612_1
        value_5 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_3, value_4, True)
        if value_5:
            value_7 = local_t2p_l30_f4b3324412_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[10].get() if value_8._addressed & (1 << 10) else value_8._fields[10])
            value_10 = local_t2p_l31_c45a39a612_1
            value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_10, True)
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "checked", True)
            value_6 = value_12
        else:
            value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_6 = value_13
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb = False
def fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
        local_t2p_l85_d19e62c43f_1 = local_t2p_l85_d19e62c43f_1._value if not local_t2p_l85_d19e62c43f_1._state else local_t2p_l85_d19e62c43f_1.get()
        local_t2p_l86_e42fdd540d_2 = local_t2p_l86_e42fdd540d_2._value if not local_t2p_l86_e42fdd540d_2._state else local_t2p_l86_e42fdd540d_2.get()
        local_t2p_l87_b8501ed3b0_3 = local_t2p_l87_b8501ed3b0_3._value if not local_t2p_l87_b8501ed3b0_3._state else local_t2p_l87_b8501ed3b0_3.get()
    global _linked_fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb, unit_0b1c3bff8510, unit_35b2ab2ca7b5, unit_3d0c4d3b503e, unit_42844f8c6129, unit_48c1dcfe8c6f, unit_51fda80c043a, unit_5a475095fe6b, unit_628c875e6a60, unit_63d147cc25ef, unit_6d494b0c8e2e, unit_76da72ea933b, unit_7d7329cf44ae, unit_8bbb157562b1, unit_94fcf8ebe408, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b1f6539e7382, unit_c2a8bed8a9b9, unit_c5fed1039dd5, unit_c88a2e835aed, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_9 as unit_35b2ab2ca7b5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_0 as unit_63d147cc25ef
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb = True
    try:
        value_5 = local_t2p_l87_b8501ed3b0_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        if value_6:
            value_8 = local_t2p_l87_b8501ed3b0_3
            value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "constructor", True)
            value_7 = value_9
        else:
            value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_7 = value_10
        value_11 = local_t2p_l84_b80febd6a6_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_13, True)
        value_15 = not (value_14)
        if value_15:
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Invalid item", True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l86_e42fdd540d_2
        value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_17, value_18, "Lt", True)
        if value_19:
            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_21 = local_t2p_l86_e42fdd540d_2
            value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_21, True)
            value_23 = "Position " + value_22
            value_24 = value_23 + " cannot be less than 0"
            value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_20, value_24, True)
            value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_25, True)
            return value_26
        else:
            pass
        value_27 = local_t2p_l85_d19e62c43f_1
        def value_28():
            def invoke():
                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846(state)
            def clone():
                return value_28()
            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846), (state, ))
        value_29 = value_28()
        value_30 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_27, "getItemCount", value_29, True)
        local_t2p_l88_53a4f681e3_30 = value_30
        value_32 = local_t2p_l86_e42fdd540d_2
        value_33 = local_t2p_l88_53a4f681e3_30
        value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_32, value_33, "Gt", True)
        if value_34:
            value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_36 = local_t2p_l86_e42fdd540d_2
            value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_36, True)
            value_38 = "Position " + value_37
            value_39 = value_38 + " cannot be greater than the total MenuItem count"
            value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_35, value_39, True)
            value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_40, True)
            return value_41
        else:
            pass
        value_42 = local_t2p_l87_b8501ed3b0_3
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "type", True)
        local_t2p_l89_8ab40717a2_43 = value_43
        value_45 = local_t2p_l89_8ab40717a2_43
        value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "separator", True)
        value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_45, value_46, True)
        if value_47:
            value_48 = local_t2p_l85_d19e62c43f_1
            value_49 = local_t2p_l86_e42fdd540d_2
            value_50 = _Cell(value_49)
            def value_51(capture0):
                def invoke():
                    return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11(state, capture0)
                def clone():
                    value_52 = capture0._value if not capture0._state else capture0.get()
                    value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                    value_54 = _Cell(value_53)
                    return value_51(value_54)
                return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11), (state, capture0,))
            value_55 = value_51(value_50)
            value_56 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_48, "insertSeparator", value_55, True)
        else:
            value_57 = local_t2p_l89_8ab40717a2_43
            value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "radio", True)
            value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_57, value_58, True)
            if value_59:
                value_60 = local_t2p_l87_b8501ed3b0_3
                value_61 = local_t2p_l84_b80febd6a6_0
                value_62 = _Cell(value_61)
                value_63 = local_t2p_l85_d19e62c43f_1
                value_64 = _Cell(value_63)
                value_65 = local_t2p_l86_e42fdd540d_2
                value_66 = _Cell(value_65)
                def value_67(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24(state, capture0, capture1, capture2)
                    def clone():
                        value_68 = capture0._value if not capture0._state else capture0.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture1._value if not capture1._state else capture1.get()
                        value_71 = _storage._copy_e18b50ad06c684(value_70, True)
                        value_72 = _Cell(value_71)
                        value_73 = capture2._value if not capture2._state else capture2.get()
                        value_74 = _storage._copy_e18b50ad06c684(value_73, True)
                        value_75 = _Cell(value_74)
                        return value_67(value_69, value_72, value_75)
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24), (state, capture0, capture1, capture2,))
                value_76 = value_67(value_62, value_64, value_66)
                value_77 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_60, "overrideReadOnlyProperty", value_76, True)
                value_78 = local_t2p_l85_d19e62c43f_1
                value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, "groupsMap", True)
                local_t2p_l90_7eadb0def4_79 = value_79
                value_81 = local_t2p_l87_b8501ed3b0_3
                value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "groupId", True)
                local_t2p_l91_73f9084c56_82 = value_82
                value_84 = local_t2p_l90_7eadb0def4_79
                value_85 = local_t2p_l91_73f9084c56_82
                value_86 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_84, value_85, True)
                value_87 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_86, True)
                if value_87:
                    value_88 = local_t2p_l90_7eadb0def4_79
                    value_89 = local_t2p_l91_73f9084c56_82
                    value_90 = _Vector([], 0)
                    local_t2p_l92_887e886a3b_90 = _Cell(value_90)
                    value_92 = local_t2p_l92_887e886a3b_90
                    value_93 = value_92
                    value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_93, True)
                    value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1(state, value_88, value_89, value_94, True)
                else:
                    pass
                value_96 = local_t2p_l85_d19e62c43f_1
                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, "groupsMap", True)
                value_98 = local_t2p_l87_b8501ed3b0_3
                value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_98, "groupId", True)
                value_100 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_97, value_99, True)
                value_101 = local_t2p_l87_b8501ed3b0_3
                value_102 = _Cell(value_101)
                def value_103(capture0):
                    def invoke():
                        return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7(state, capture0)
                    def clone():
                        value_104 = capture0._value if not capture0._state else capture0.get()
                        value_105 = _storage._copy_e18b50ad06c684(value_104, True)
                        value_106 = _Cell(value_105)
                        return value_103(value_106)
                    return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7), (state, capture0,))
                value_107 = value_103(value_102)
                value_108 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_100, "push", value_107, True)
                value_109 = local_t2p_l84_b80febd6a6_0
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109._value if not value_109._state else value_109.get()
                value_111 = (value_110._fields[8].get() if value_110._addressed & (1 << 8) else value_110._fields[8])
                value_112 = local_t2p_l87_b8501ed3b0_3
                value_113 = _Cell(value_112)
                def value_114(capture0):
                    def invoke():
                        return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be(state, capture0)
                    def clone():
                        value_115 = capture0._value if not capture0._state else capture0.get()
                        value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                        value_117 = _Cell(value_116)
                        return value_114(value_117)
                    return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be), (state, capture0,))
                value_118 = value_114(value_113)
                value_119 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_111, "set", value_118, True)
                value_120 = local_t2p_l87_b8501ed3b0_3
                value_121 = _Cell("enumerable")
                value_122 = _Cell("get")
                value_123 = _Cell("set")
                value_124 = _Vector([value_121, value_122, value_123], 3)
                local_t2p_l93_bae8f70828_124 = _Cell(value_124)
                value_126 = local_t2p_l93_bae8f70828_124
                value_127 = value_126
                value_128 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
                value_129 = _Cell(value_128)
                value_130 = local_t2p_l84_b80febd6a6_0
                value_131 = _Cell(value_130)
                value_132 = local_t2p_l87_b8501ed3b0_3
                value_133 = _Cell(value_132)
                def value_134(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_135 = capture0._value if not capture0._state else capture0.get()
                        value_136 = _Cell(value_135)
                        value_137 = capture1._value if not capture1._state else capture1.get()
                        value_138 = _storage._copy_e18b50ad06c684(value_137, True)
                        value_139 = _Cell(value_138)
                        return value_134(value_136, value_139)
                    return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76), (state, capture0, capture1,))
                value_140 = value_134(value_131, value_133)
                value_141 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, "get", 0.0, "()=>c.get(e)", value_140, True)
                value_142 = _Cell(value_141)
                value_143 = local_t2p_l84_b80febd6a6_0
                value_144 = _Cell(value_143)
                value_145 = local_t2p_l85_d19e62c43f_1
                value_146 = _Cell(value_145)
                value_147 = local_t2p_l87_b8501ed3b0_3
                value_148 = _Cell(value_147)
                def value_149(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_150 = capture0._value if not capture0._state else capture0.get()
                        value_151 = _Cell(value_150)
                        value_152 = capture1._value if not capture1._state else capture1.get()
                        value_153 = _storage._copy_e18b50ad06c684(value_152, True)
                        value_154 = _Cell(value_153)
                        value_155 = capture2._value if not capture2._state else capture2.get()
                        value_156 = _storage._copy_e18b50ad06c684(value_155, True)
                        value_157 = _Cell(value_156)
                        return value_149(value_151, value_154, value_157)
                    return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a), (state, capture0, capture1, capture2,))
                value_158 = value_149(value_144, value_146, value_148)
                value_159 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, "set", 0.0, "()=>{for(const t of this.groupsMap[e.groupId])t!==e&&c.set(t,!1);c.set(e,!0)}", value_158, True)
                value_160 = _Cell(value_159)
                value_161 = _Vector([value_129, value_142, value_160], 3)
                local_t2p_l94_457d2acd90_161 = _Cell(value_161)
                value_163 = local_t2p_l94_457d2acd90_161
                value_164 = value_163
                value_165 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_127, value_164, True)
                value_166 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_120, "checked", value_165, True)
                value_167 = local_t2p_l85_d19e62c43f_1
                value_168 = local_t2p_l86_e42fdd540d_2
                value_169 = _Cell(value_168)
                value_170 = local_t2p_l87_b8501ed3b0_3
                value_171 = _Cell(value_170)
                def value_172(capture0, capture1):
                    def invoke():
                        return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded(state, capture0, capture1)
                    def clone():
                        value_173 = capture0._value if not capture0._state else capture0.get()
                        value_174 = _storage._copy_e18b50ad06c684(value_173, True)
                        value_175 = _Cell(value_174)
                        value_176 = capture1._value if not capture1._state else capture1.get()
                        value_177 = _storage._copy_e18b50ad06c684(value_176, True)
                        value_178 = _Cell(value_177)
                        return value_172(value_175, value_178)
                    return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded), (state, capture0, capture1,))
                value_179 = value_172(value_169, value_171)
                value_180 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_167, "insertRadioItem", value_179, True)
            else:
                value_181 = local_t2p_l89_8ab40717a2_43
                value_182 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "submenu", True)
                value_183 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_181, value_182, True)
                value_184 = value_183
                if not value_183:
                    value_185 = local_t2p_l89_8ab40717a2_43
                    value_186 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "palette", True)
                    value_187 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_185, value_186, True)
                    value_184 = value_187
                if value_184:
                    value_188 = local_t2p_l85_d19e62c43f_1
                    value_189 = local_t2p_l86_e42fdd540d_2
                    value_190 = _Cell(value_189)
                    value_191 = local_t2p_l87_b8501ed3b0_3
                    value_192 = _Cell(value_191)
                    def value_193(capture0, capture1):
                        def invoke():
                            return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4(state, capture0, capture1)
                        def clone():
                            value_194 = capture0._value if not capture0._state else capture0.get()
                            value_195 = _storage._copy_e18b50ad06c684(value_194, True)
                            value_196 = _Cell(value_195)
                            value_197 = capture1._value if not capture1._state else capture1.get()
                            value_198 = _storage._copy_e18b50ad06c684(value_197, True)
                            value_199 = _Cell(value_198)
                            return value_193(value_196, value_199)
                        return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4), (state, capture0, capture1,))
                    value_200 = value_193(value_190, value_192)
                    value_201 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_188, "insertSubMenu", value_200, True)
                else:
                    value_202 = local_t2p_l89_8ab40717a2_43
                    value_203 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "checkbox", True)
                    value_204 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_202, value_203, True)
                    if value_204:
                        value_205 = local_t2p_l85_d19e62c43f_1
                        value_206 = local_t2p_l86_e42fdd540d_2
                        value_207 = _Cell(value_206)
                        value_208 = local_t2p_l87_b8501ed3b0_3
                        value_209 = _Cell(value_208)
                        def value_210(capture0, capture1):
                            def invoke():
                                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256(state, capture0, capture1)
                            def clone():
                                value_211 = capture0._value if not capture0._state else capture0.get()
                                value_212 = _storage._copy_e18b50ad06c684(value_211, True)
                                value_213 = _Cell(value_212)
                                value_214 = capture1._value if not capture1._state else capture1.get()
                                value_215 = _storage._copy_e18b50ad06c684(value_214, True)
                                value_216 = _Cell(value_215)
                                return value_210(value_213, value_216)
                            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256), (state, capture0, capture1,))
                        value_217 = value_210(value_207, value_209)
                        value_218 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_205, "insertCheckItem", value_217, True)
                    else:
                        value_219 = local_t2p_l89_8ab40717a2_43
                        value_220 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "normal", True)
                        value_221 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_219, value_220, True)
                        value_222 = value_221
                        if not value_221:
                            value_223 = local_t2p_l89_8ab40717a2_43
                            value_224 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "header", True)
                            value_225 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_223, value_224, True)
                            value_222 = value_225
                        if value_222:
                            value_226 = local_t2p_l85_d19e62c43f_1
                            value_227 = local_t2p_l86_e42fdd540d_2
                            value_228 = _Cell(value_227)
                            value_229 = local_t2p_l87_b8501ed3b0_3
                            value_230 = _Cell(value_229)
                            def value_231(capture0, capture1):
                                def invoke():
                                    return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d(state, capture0, capture1)
                                def clone():
                                    value_232 = capture0._value if not capture0._state else capture0.get()
                                    value_233 = _storage._copy_e18b50ad06c684(value_232, True)
                                    value_234 = _Cell(value_233)
                                    value_235 = capture1._value if not capture1._state else capture1.get()
                                    value_236 = _storage._copy_e18b50ad06c684(value_235, True)
                                    value_237 = _Cell(value_236)
                                    return value_231(value_234, value_237)
                                return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d), (state, capture0, capture1,))
                            value_238 = value_231(value_228, value_230)
                            value_239 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_226, "insertItem", value_238, True)
                        else:
                            value_240 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron Menu insert requires an admitted item type", True)
                            return value_240
        value_241 = local_t2p_l87_b8501ed3b0_3
        value_242 = local_t2p_l85_d19e62c43f_1
        value_243 = _Cell(value_242)
        def value_244(capture0):
            def invoke():
                return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955(state, capture0)
            def clone():
                value_245 = capture0._value if not capture0._state else capture0.get()
                value_246 = _storage._copy_e18b50ad06c684(value_245, True)
                value_247 = _Cell(value_246)
                return value_244(value_247)
            return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955), (state, capture0,))
        value_248 = value_244(value_243)
        value_249 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_241, "overrideReadOnlyProperty", value_248, True)
        value_250 = local_t2p_l85_d19e62c43f_1
        value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_250, "items", True)
        value_252 = local_t2p_l86_e42fdd540d_2
        value_253 = _Cell(value_252)
        value_254 = local_t2p_l87_b8501ed3b0_3
        value_255 = _Cell(value_254)
        def value_256(capture0, capture1):
            def invoke():
                return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5(state, capture0, capture1)
            def clone():
                value_257 = capture0._value if not capture0._state else capture0.get()
                value_258 = _storage._copy_e18b50ad06c684(value_257, True)
                value_259 = _Cell(value_258)
                value_260 = capture1._value if not capture1._state else capture1.get()
                value_261 = _storage._copy_e18b50ad06c684(value_260, True)
                value_262 = _Cell(value_261)
                return value_256(value_259, value_262)
            return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5), (state, capture0, capture1,))
        value_263 = value_256(value_253, value_255)
        value_264 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_251, "splice", value_263, True)
        value_265 = local_t2p_l85_d19e62c43f_1
        value_266 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_265, "commandsMap", True)
        value_267 = local_t2p_l87_b8501ed3b0_3
        value_268 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_267, "commandId", True)
        value_269 = local_t2p_l87_b8501ed3b0_3
        value_270 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1(state, value_266, value_268, value_269, True)
        value_271 = local_t2p_l87_b8501ed3b0_3
        value_272 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_271, "toolTip", True)
        value_273 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_272, True)
        if value_273:
            value_274 = local_t2p_l85_d19e62c43f_1
            value_275 = local_t2p_l86_e42fdd540d_2
            value_276 = _Cell(value_275)
            value_277 = local_t2p_l87_b8501ed3b0_3
            value_278 = _Cell(value_277)
            def value_279(capture0, capture1):
                def invoke():
                    return unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f(state, capture0, capture1)
                def clone():
                    value_280 = capture0._value if not capture0._state else capture0.get()
                    value_281 = _storage._copy_e18b50ad06c684(value_280, True)
                    value_282 = _Cell(value_281)
                    value_283 = capture1._value if not capture1._state else capture1.get()
                    value_284 = _storage._copy_e18b50ad06c684(value_283, True)
                    value_285 = _Cell(value_284)
                    return value_279(value_282, value_285)
                return _Function(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f, invoke, clone, state._function_code(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f), (state, capture0, capture1,))
            value_286 = value_279(value_276, value_278)
            value_287 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_274, "setToolTip", value_286, True)
        else:
            pass
        value_288 = local_t2p_l87_b8501ed3b0_3
        value_289 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_288, "icon", True)
        value_290 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_289, True)
        if value_290:
            value_291 = local_t2p_l85_d19e62c43f_1
            value_292 = local_t2p_l86_e42fdd540d_2
            value_293 = _Cell(value_292)
            value_294 = local_t2p_l87_b8501ed3b0_3
            value_295 = _Cell(value_294)
            def value_296(capture0, capture1):
                def invoke():
                    return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77(state, capture0, capture1)
                def clone():
                    value_297 = capture0._value if not capture0._state else capture0.get()
                    value_298 = _storage._copy_e18b50ad06c684(value_297, True)
                    value_299 = _Cell(value_298)
                    value_300 = capture1._value if not capture1._state else capture1.get()
                    value_301 = _storage._copy_e18b50ad06c684(value_300, True)
                    value_302 = _Cell(value_301)
                    return value_296(value_299, value_302)
                return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77), (state, capture0, capture1,))
            value_303 = value_296(value_293, value_295)
            value_304 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_291, "setIcon", value_303, True)
        else:
            pass
        value_305 = local_t2p_l87_b8501ed3b0_3
        value_306 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_305, "role", True)
        value_307 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_306, True)
        if value_307:
            value_308 = local_t2p_l85_d19e62c43f_1
            value_309 = local_t2p_l86_e42fdd540d_2
            value_310 = _Cell(value_309)
            value_311 = local_t2p_l87_b8501ed3b0_3
            value_312 = _Cell(value_311)
            def value_313(capture0, capture1):
                def invoke():
                    return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203(state, capture0, capture1)
                def clone():
                    value_314 = capture0._value if not capture0._state else capture0.get()
                    value_315 = _storage._copy_e18b50ad06c684(value_314, True)
                    value_316 = _Cell(value_315)
                    value_317 = capture1._value if not capture1._state else capture1.get()
                    value_318 = _storage._copy_e18b50ad06c684(value_317, True)
                    value_319 = _Cell(value_318)
                    return value_313(value_316, value_319)
                return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203), (state, capture0, capture1,))
            value_320 = value_313(value_310, value_312)
            value_321 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_308, "setRole", value_320, True)
        else:
            pass
        value_322 = local_t2p_l87_b8501ed3b0_3
        value_323 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_322, "type", True)
        value_324 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "palette", True)
        value_325 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_323, value_324, True)
        value_326 = value_325
        if not value_325:
            value_327 = local_t2p_l87_b8501ed3b0_3
            value_328 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_327, "type", True)
            value_329 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "header", True)
            value_330 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_328, value_329, True)
            value_326 = value_330
        if value_326:
            value_331 = local_t2p_l85_d19e62c43f_1
            value_332 = local_t2p_l86_e42fdd540d_2
            value_333 = _Cell(value_332)
            value_334 = local_t2p_l87_b8501ed3b0_3
            value_335 = _Cell(value_334)
            def value_336(capture0, capture1):
                def invoke():
                    return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3(state, capture0, capture1)
                def clone():
                    value_337 = capture0._value if not capture0._state else capture0.get()
                    value_338 = _storage._copy_e18b50ad06c684(value_337, True)
                    value_339 = _Cell(value_338)
                    value_340 = capture1._value if not capture1._state else capture1.get()
                    value_341 = _storage._copy_e18b50ad06c684(value_340, True)
                    value_342 = _Cell(value_341)
                    return value_336(value_339, value_342)
                return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3), (state, capture0, capture1,))
            value_343 = value_336(value_333, value_335)
            value_344 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_331, "setCustomType", value_343, True)
        else:
            pass
        value_345 = local_t2p_l87_b8501ed3b0_3
        value_346 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_345, "badge", True)
        value_347 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_346, True)
        if value_347:
            value_348 = local_t2p_l85_d19e62c43f_1
            value_349 = local_t2p_l86_e42fdd540d_2
            value_350 = _Cell(value_349)
            value_351 = local_t2p_l87_b8501ed3b0_3
            value_352 = _Cell(value_351)
            def value_353(capture0, capture1):
                def invoke():
                    return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a(state, capture0, capture1)
                def clone():
                    value_354 = capture0._value if not capture0._state else capture0.get()
                    value_355 = _storage._copy_e18b50ad06c684(value_354, True)
                    value_356 = _Cell(value_355)
                    value_357 = capture1._value if not capture1._state else capture1.get()
                    value_358 = _storage._copy_e18b50ad06c684(value_357, True)
                    value_359 = _Cell(value_358)
                    return value_353(value_356, value_359)
                return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a), (state, capture0, capture1,))
            value_360 = value_353(value_350, value_352)
            value_361 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_348, "setBadge", value_360, True)
        else:
            pass
        value_362 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_362
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l224_cf6aece5de_1 = _Cell(value_1)
        value_3 = local_t2p_l224_cf6aece5de_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4(state, local_t2p_l253_976a7ba71d_0, local_t2p_l254_9eb1c5a67d_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4"
    if not _by_value:
        local_t2p_l253_976a7ba71d_0 = local_t2p_l253_976a7ba71d_0._value if not local_t2p_l253_976a7ba71d_0._state else local_t2p_l253_976a7ba71d_0.get()
        local_t2p_l254_9eb1c5a67d_1 = local_t2p_l254_9eb1c5a67d_1._value if not local_t2p_l254_9eb1c5a67d_1._state else local_t2p_l254_9eb1c5a67d_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4, unit_94fcf8ebe408, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4 = True
    try:
        value_3 = local_t2p_l254_9eb1c5a67d_1
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l253_976a7ba71d_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_6, True)
        if value_7:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            value_8 = value_9
        else:
            value_10 = local_t2p_l253_976a7ba71d_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_8 = value_11
        value_12 = _Cell(value_8)
        value_13 = _Vector([value_4, value_12], 2)
        local_t2p_l255_f3b5395029_13 = _Cell(value_13)
        value_15 = local_t2p_l255_f3b5395029_13
        value_16 = value_15
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18(state, local_t2p_l264_f5e4a8caf5_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18"
    if not _by_value:
        local_t2p_l264_f5e4a8caf5_0 = local_t2p_l264_f5e4a8caf5_0._value if not local_t2p_l264_f5e4a8caf5_0._state else local_t2p_l264_f5e4a8caf5_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18 = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l264_f5e4a8caf5_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = local_t2p_l264_f5e4a8caf5_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
        value_10 = value_9 + 1.0
        if value_2 is not None:
            raise value_2
        value_3._cell(6).value = value_10
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "commandId", True)
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l264_f5e4a8caf5_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
        value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_15, True)
        value_17 = _Cell(value_16)
        value_18 = _Vector([value_12, value_17], 2)
        local_t2p_l265_b22032509d_18 = _Cell(value_18)
        value_20 = local_t2p_l265_b22032509d_18
        value_21 = value_20
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24(state, local_t2p_l283_a60f7df81f_0, local_t2p_l284_dfa7d30a39_1, local_t2p_l285_2425caa580_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24"
    if not _by_value:
        local_t2p_l283_a60f7df81f_0 = local_t2p_l283_a60f7df81f_0._value if not local_t2p_l283_a60f7df81f_0._state else local_t2p_l283_a60f7df81f_0.get()
        local_t2p_l284_dfa7d30a39_1 = local_t2p_l284_dfa7d30a39_1._value if not local_t2p_l284_dfa7d30a39_1._state else local_t2p_l284_dfa7d30a39_1.get()
        local_t2p_l285_2425caa580_2 = local_t2p_l285_2425caa580_2._value if not local_t2p_l285_2425caa580_2._state else local_t2p_l285_2425caa580_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24 = True
    try:
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "groupId", True)
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l283_a60f7df81f_0
        value_7 = local_t2p_l284_dfa7d30a39_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "items", True)
        value_9 = local_t2p_l285_2425caa580_2
        value_10 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1(state, value_6, value_8, value_9, True)
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_5, value_11], 2)
        local_t2p_l286_8dc26dbca8_12 = _Cell(value_12)
        value_14 = local_t2p_l286_8dc26dbca8_12
        value_15 = value_14
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0"
    if not _by_value:
        local_t2p_l374_9ec5c4477e_0 = local_t2p_l374_9ec5c4477e_0._value if not local_t2p_l374_9ec5c4477e_0._state else local_t2p_l374_9ec5c4477e_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c88a2e835aed, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0 = True
    try:
        value_4 = local_t2p_l374_9ec5c4477e_0
        value_5 = local_t2p_l374_9ec5c4477e_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "prototype", True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_8, value_9, True)
        value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_10, True)
        value_12 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b(state, value_4, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979(state, local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1, local_t2p_l433_9754cc4ce1_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979"
    if not _by_value:
        local_t2p_l431_a3c7a6ae7b_0 = local_t2p_l431_a3c7a6ae7b_0._value if not local_t2p_l431_a3c7a6ae7b_0._state else local_t2p_l431_a3c7a6ae7b_0.get()
        local_t2p_l432_a407c87dff_1 = local_t2p_l432_a407c87dff_1._value if not local_t2p_l432_a407c87dff_1._state else local_t2p_l432_a407c87dff_1.get()
        local_t2p_l433_9754cc4ce1_2 = local_t2p_l433_9754cc4ce1_2._value if not local_t2p_l433_9754cc4ce1_2._state else local_t2p_l433_9754cc4ce1_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979, unit_3d0c4d3b503e, unit_48c1dcfe8c6f, unit_628c875e6a60, unit_76da72ea933b, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979 = True
    try:
        value_4 = local_t2p_l432_a407c87dff_1
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "groupsMap", True)
        value_6 = local_t2p_l433_9754cc4ce1_2
        value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_5, value_6, True)
        local_t2p_l434_82ee72bd7a_7 = value_7
        value_9 = local_t2p_l434_82ee72bd7a_7
        def value_10():
            def invoke():
                return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9(state)
            def clone():
                return value_10()
            return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9), (state, ))
        value_11 = value_10()
        value_12 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_9, "find", value_11, True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        value_14 = not (value_13)
        if value_14:
            value_15 = local_t2p_l431_a3c7a6ae7b_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[8].get() if value_16._addressed & (1 << 8) else value_16._fields[8])
            value_18 = local_t2p_l432_a407c87dff_1
            value_19 = _Cell(value_18)
            value_20 = local_t2p_l433_9754cc4ce1_2
            value_21 = _Cell(value_20)
            def value_22(capture0, capture1):
                def invoke():
                    return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10(state, capture0, capture1)
                def clone():
                    value_23 = capture0._value if not capture0._state else capture0.get()
                    value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                    value_25 = _Cell(value_24)
                    value_26 = capture1._value if not capture1._state else capture1.get()
                    value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                    value_28 = _Cell(value_27)
                    return value_22(value_25, value_28)
                return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10), (state, capture0, capture1,))
            value_29 = value_22(value_19, value_21)
            value_30 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_17, "set", value_29, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value
