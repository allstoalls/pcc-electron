# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, local_t2p_l5_b0cb50bf84_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
    _leaf_result = None
    value_2 = local_t2p_l5_b0cb50bf84_0
    value_3 = value_2.tag
    value_4 = value_3 == 0
    value_5 = value_4
    if not value_4:
        value_6 = local_t2p_l5_b0cb50bf84_0
        value_7 = value_6.tag
        value_8 = value_7 == 1
        value_5 = value_8
    _leaf_result = value_5
    return _leaf_result

_linked_fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541 = False
def fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541"
    if not _by_value:
        local_t2p_l8_73d7c64049_0 = local_t2p_l8_73d7c64049_0._value if not local_t2p_l8_73d7c64049_0._state else local_t2p_l8_73d7c64049_0.get()
        local_t2p_l9_48b1474cb7_1 = local_t2p_l9_48b1474cb7_1._value if not local_t2p_l9_48b1474cb7_1._state else local_t2p_l9_48b1474cb7_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541, unit_232313f05355, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541 = True
    try:
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l10_bfb1783f2d_3 = value_3
        local_t2p_l11_3de17e38ad_4 = 0.0
        while True:
            value_6 = local_t2p_l11_3de17e38ad_4
            value_7 = local_t2p_l8_73d7c64049_0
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
                value_14 = local_t2p_l10_bfb1783f2d_3
                value_15 = local_t2p_l8_73d7c64049_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = local_t2p_l11_3de17e38ad_4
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
                value_21 = local_t2p_l9_48b1474cb7_1
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l11_3de17e38ad_4
                value_24 = value_23
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_25 < 0 or value_25 >= len(value_22.cells):
                    raise PortableFault(1, None)
                value_26 = value_22.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, value_20, value_26, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_28 = local_t2p_l11_3de17e38ad_4
                value_29 = value_28 + 1.0
                local_t2p_l11_3de17e38ad_4 = value_29
            except _Continue:
                continue
            except _Break:
                break
        value_30 = local_t2p_l10_bfb1783f2d_3
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1 = False
def fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1"
    if not _by_value:
        local_t2p_l76_7abea40ec6_0 = local_t2p_l76_7abea40ec6_0._value if not local_t2p_l76_7abea40ec6_0._state else local_t2p_l76_7abea40ec6_0.get()
        local_t2p_l77_93acd82ba8_1 = local_t2p_l77_93acd82ba8_1._value if not local_t2p_l77_93acd82ba8_1._state else local_t2p_l77_93acd82ba8_1.get()
        local_t2p_l78_74f2c69a00_2 = local_t2p_l78_74f2c69a00_2._value if not local_t2p_l78_74f2c69a00_2._state else local_t2p_l78_74f2c69a00_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1 = True
    try:
        value_4 = local_t2p_l78_74f2c69a00_2
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_4, True)
        local_t2p_l79_e582939d8a_5 = value_5
        value_7 = local_t2p_l79_e582939d8a_5
        value_8 = value_7 > 0.0
        if value_8:
            value_9 = local_t2p_l79_e582939d8a_5
            value_10 = value_9 - 1.0
            local_t2p_l80_57d75c6e32_10 = value_10
            while True:
                value_12 = local_t2p_l80_57d75c6e32_10
                value_13 = value_12 >= 0.0
                value_14 = value_13
                if not value_14:
                    break
                try:
                    value_15 = local_t2p_l77_93acd82ba8_1
                    value_16 = local_t2p_l80_57d75c6e32_10
                    value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_15, value_16, True)
                    local_t2p_l81_ac80d6242e_17 = value_17
                    value_19 = local_t2p_l81_ac80d6242e_17
                    value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "type", True)
                    value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "radio", True)
                    value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_21, True)
                    if value_22:
                        value_23 = local_t2p_l81_ac80d6242e_17
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "groupId", True)
                        return value_24
                    else:
                        pass
                    value_25 = local_t2p_l81_ac80d6242e_17
                    value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "type", True)
                    value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "separator", True)
                    value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_26, value_27, True)
                    if value_28:
                        raise _Break()
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_29 = local_t2p_l80_57d75c6e32_10
                    value_30 = value_29 - 1.0
                    local_t2p_l80_57d75c6e32_10 = value_30
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            value_31 = local_t2p_l79_e582939d8a_5
            value_32 = local_t2p_l77_93acd82ba8_1
            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "length", True)
            value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_33, True)
            value_35 = value_31 < value_34
            if value_35:
                value_36 = local_t2p_l79_e582939d8a_5
                local_t2p_l82_620cd159b2_36 = value_36
                while True:
                    value_38 = local_t2p_l82_620cd159b2_36
                    value_39 = local_t2p_l77_93acd82ba8_1
                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "length", True)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_40, True)
                    value_42 = value_41 - 1.0
                    value_43 = value_38 <= value_42
                    value_44 = value_43
                    if not value_44:
                        break
                    try:
                        value_45 = local_t2p_l77_93acd82ba8_1
                        value_46 = local_t2p_l82_620cd159b2_36
                        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_45, value_46, True)
                        local_t2p_l83_8862fa430a_47 = value_47
                        value_49 = local_t2p_l83_8862fa430a_47
                        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "type", True)
                        value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "radio", True)
                        value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_50, value_51, True)
                        if value_52:
                            value_53 = local_t2p_l83_8862fa430a_47
                            value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "groupId", True)
                            return value_54
                        else:
                            pass
                        value_55 = local_t2p_l83_8862fa430a_47
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "type", True)
                        value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "separator", True)
                        value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_56, value_57, True)
                        if value_58:
                            raise _Break()
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_59 = local_t2p_l82_620cd159b2_36
                        value_60 = value_59 + 1.0
                        local_t2p_l82_620cd159b2_36 = value_60
                    except _Continue:
                        continue
                    except _Break:
                        break
            else:
                pass
        value_61 = None
        try:
            value_63 = local_t2p_l76_7abea40ec6_0
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_62 = value_64
        except PortableFault as value_65:
            value_61 = value_65
            value_62 = None
        value_66 = local_t2p_l76_7abea40ec6_0
        if value_66 is None:
            raise PortableFault(1, None)
        value_67 = value_66._value if not value_66._state else value_66.get()
        value_68 = (value_67._fields[7].get() if value_67._addressed & (1 << 7) else value_67._fields[7])
        value_69 = value_68 + 1.0
        if value_61 is not None:
            raise value_61
        value_62._cell(7).value = value_69
        value_70 = local_t2p_l76_7abea40ec6_0
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = (value_71._fields[7].get() if value_71._addressed & (1 << 7) else value_71._fields[7])
        value_73 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_72, True)
        return value_73
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3 = False
def fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3"
    if not _by_value:
        local_t2p_l162_8080691cd2_0 = local_t2p_l162_8080691cd2_0._value if not local_t2p_l162_8080691cd2_0._state else local_t2p_l162_8080691cd2_0.get()
        local_t2p_l163_2b47db7f96_1 = local_t2p_l163_2b47db7f96_1._value if not local_t2p_l163_2b47db7f96_1._state else local_t2p_l163_2b47db7f96_1.get()
        local_t2p_l164_eedf7b2887_2 = local_t2p_l164_eedf7b2887_2._value if not local_t2p_l164_eedf7b2887_2._state else local_t2p_l164_eedf7b2887_2.get()
        local_t2p_l165_e9f40e69ab_3 = local_t2p_l165_e9f40e69ab_3._value if not local_t2p_l165_e9f40e69ab_3._state else local_t2p_l165_e9f40e69ab_3.get()
    global _linked_fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5a475095fe6b, unit_628c875e6a60, unit_a3f5c78ce292, unit_b1f6539e7382, unit_c5fed1039dd5, unit_c88a2e835aed, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3 = True
    try:
        value_5 = local_t2p_l163_2b47db7f96_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "commandsMap", True)
        value_7 = local_t2p_l165_e9f40e69ab_3
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_6, value_8, True)
        local_t2p_l166_17780fbaaa_9 = value_9
        value_11 = local_t2p_l164_eedf7b2887_2
        value_12 = value_11 == "_isCommandIdChecked"
        if value_12:
            value_13 = local_t2p_l166_17780fbaaa_9
            value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
            if value_14:
                value_16 = local_t2p_l166_17780fbaaa_9
                def value_17():
                    def invoke():
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff(state)
                    def clone():
                        return value_17()
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff), (state, ))
                value_18 = value_17()
                value_19 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_16, "getCheckStatus", value_18, True)
                value_15 = value_19
            else:
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
                value_15 = value_20
            return value_15
        else:
            pass
        value_21 = local_t2p_l164_eedf7b2887_2
        value_22 = value_21 == "_isCommandIdEnabled"
        if value_22:
            value_23 = local_t2p_l166_17780fbaaa_9
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
            value_25 = not (value_24)
            if value_25:
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
                return value_26
            else:
                pass
            value_27 = local_t2p_l162_8080691cd2_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[4].get() if value_28._addressed & (1 << 4) else value_28._fields[4])
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31.invoke()
            local_t2p_l167_539316a31d_32 = value_32
            value_34 = local_t2p_l166_17780fbaaa_9
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "role", True)
            value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "minimize", True)
            value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_35, value_36, True)
            value_38 = value_37
            if value_37:
                value_39 = local_t2p_l167_539316a31d_32
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
                value_38 = value_40
            if value_38:
                value_41 = local_t2p_l167_539316a31d_32
                def value_42():
                    def invoke():
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf(state)
                    def clone():
                        return value_42()
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf), (state, ))
                value_43 = value_42()
                value_44 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_41, "isMinimizable", value_43, True)
                return value_44
            else:
                pass
            value_45 = local_t2p_l166_17780fbaaa_9
            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "role", True)
            value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "togglefullscreen", True)
            value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_46, value_47, True)
            value_49 = value_48
            if value_48:
                value_50 = local_t2p_l167_539316a31d_32
                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50, True)
                value_49 = value_51
            if value_49:
                value_52 = local_t2p_l167_539316a31d_32
                def value_53():
                    def invoke():
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573(state)
                    def clone():
                        return value_53()
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573), (state, ))
                value_54 = value_53()
                value_55 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_52, "isFullScreenable", value_54, True)
                return value_55
            else:
                pass
            value_56 = local_t2p_l166_17780fbaaa_9
            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "role", True)
            value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "close", True)
            value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_57, value_58, True)
            value_60 = value_59
            if value_59:
                value_61 = local_t2p_l167_539316a31d_32
                value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
                value_60 = value_62
            if value_60:
                value_63 = local_t2p_l167_539316a31d_32
                def value_64():
                    def invoke():
                        return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240(state)
                    def clone():
                        return value_64()
                    return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240), (state, ))
                value_65 = value_64()
                value_66 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_63, "isClosable", value_65, True)
                return value_66
            else:
                pass
            value_67 = local_t2p_l166_17780fbaaa_9
            value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "enabled", True)
            return value_68
        else:
            pass
        value_69 = local_t2p_l164_eedf7b2887_2
        value_70 = value_69 == "_getAcceleratorForCommandId"
        if value_70:
            value_71 = local_t2p_l166_17780fbaaa_9
            value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
            value_73 = not (value_72)
            if value_73:
                value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                return value_74
            else:
                pass
            value_75 = local_t2p_l166_17780fbaaa_9
            value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, "accelerator", True)
            local_t2p_l168_b0cb593167_76 = value_76
            value_78 = local_t2p_l168_b0cb593167_76
            value_79 = fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_78, True)
            value_80 = not (value_79)
            if value_80:
                value_81 = local_t2p_l166_17780fbaaa_9
                value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "accelerator", True)
                return value_82
            else:
                pass
            value_83 = local_t2p_l165_e9f40e69ab_3
            value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_83, 1.0, True)
            value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
            if value_85:
                value_87 = local_t2p_l166_17780fbaaa_9
                def value_88():
                    def invoke():
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7(state)
                    def clone():
                        return value_88()
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7), (state, ))
                value_89 = value_88()
                value_90 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_87, "getDefaultRoleAccelerator", value_89, True)
                value_86 = value_90
            else:
                value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_86 = value_91
            return value_86
        else:
            pass
        local_t2p_l169_cfb1510321_91 = "label"
        value_93 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
        local_t2p_l170_ee05324780_93 = _Cell(value_93)
        value_95 = local_t2p_l164_eedf7b2887_2
        value_96 = value_95 == "_shouldCommandIdWorkWhenHidden"
        if value_96:
            local_t2p_l169_cfb1510321_91 = "acceleratorWorksWhenHidden"
            value_97 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
            local_t2p_l170_ee05324780_93._value = value_97
            local_t2p_l170_ee05324780_93._state = 0
        else:
            value_98 = local_t2p_l164_eedf7b2887_2
            value_99 = value_98 == "_isCommandIdVisible"
            if value_99:
                local_t2p_l169_cfb1510321_91 = "visible"
                value_100 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
                local_t2p_l170_ee05324780_93._value = value_100
                local_t2p_l170_ee05324780_93._state = 0
            else:
                value_101 = local_t2p_l164_eedf7b2887_2
                value_102 = value_101 == "_getAccessibilityLabelForCommandId"
                if value_102:
                    local_t2p_l169_cfb1510321_91 = "accessibilityLabel"
                else:
                    value_103 = local_t2p_l164_eedf7b2887_2
                    value_104 = value_103 == "_getSecondaryLabelForCommandId"
                    if value_104:
                        local_t2p_l169_cfb1510321_91 = "sublabel"
                    else:
                        value_105 = local_t2p_l164_eedf7b2887_2
                        value_106 = value_105 == "_getIconForCommandId"
                        if value_106:
                            local_t2p_l169_cfb1510321_91 = "icon"
                            value_107 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                            local_t2p_l170_ee05324780_93._value = value_107
                            local_t2p_l170_ee05324780_93._state = 0
                        else:
                            value_108 = local_t2p_l164_eedf7b2887_2
                            value_109 = value_108 == "_shouldRegisterAcceleratorForCommandId"
                            if value_109:
                                local_t2p_l169_cfb1510321_91 = "registerAccelerator"
                                value_110 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
                                local_t2p_l170_ee05324780_93._value = value_110
                                local_t2p_l170_ee05324780_93._state = 0
                            else:
                                value_111 = local_t2p_l164_eedf7b2887_2
                                value_112 = value_111 == "_getSharingItemForCommandId"
                                if value_112:
                                    def value_113():
                                        nonlocal local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3, local_t2p_l169_cfb1510321_91
                                        local_t2p_l169_cfb1510321_91 = "sharingItem"
                                        value_114 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                                        local_t2p_l170_ee05324780_93._value = value_114
                                        local_t2p_l170_ee05324780_93._state = 0
                                    value_113()
                                else:
                                    pass
        value_115 = local_t2p_l166_17780fbaaa_9
        value_116 = fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_115, True)
        if value_116:
            value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_117 = value_118
        else:
            value_119 = local_t2p_l166_17780fbaaa_9
            value_120 = local_t2p_l169_cfb1510321_91
            value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_119, value_120, True)
            value_117 = value_121
        local_t2p_l171_a234491217_121 = value_117
        value_123 = local_t2p_l171_a234491217_121
        value_124 = fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_123, True)
        if value_124:
            value_126 = local_t2p_l170_ee05324780_93._value if not local_t2p_l170_ee05324780_93._state else local_t2p_l170_ee05324780_93.get()
            value_125 = value_126
        else:
            value_127 = local_t2p_l171_a234491217_121
            value_125 = value_127
        return value_125
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_jsElectronMenuIs_135824a993(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuIs_135824a993"
    if not _by_value:
        local_t2p_l174_40543aba3e_0 = local_t2p_l174_40543aba3e_0._value if not local_t2p_l174_40543aba3e_0._state else local_t2p_l174_40543aba3e_0.get()
        local_t2p_l175_9a4619eb6b_1 = local_t2p_l175_9a4619eb6b_1._value if not local_t2p_l175_9a4619eb6b_1._state else local_t2p_l175_9a4619eb6b_1.get()
    try:
        value_3 = local_t2p_l175_9a4619eb6b_1
        value_4 = value_3.tag
        value_5 = value_4 == 7
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l174_40543aba3e_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
            value_10 = local_t2p_l175_9a4619eb6b_1
            if value_10.tag != 7:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            if not isinstance(value_9, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
            value_12 = id(value_11) in value_9.entries
            value_6 = value_12
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b = False
def fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b(state, local_t2p_l176_e12fe5541c_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b"
    if not _by_value:
        local_t2p_l176_e12fe5541c_0 = local_t2p_l176_e12fe5541c_0._value if not local_t2p_l176_e12fe5541c_0._state else local_t2p_l176_e12fe5541c_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b, unit_628c875e6a60, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l176_e12fe5541c_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        if value_2 is not None:
            raise value_2
        value_3._cell(12).value = False
        value_7 = None
        try:
            value_9 = local_t2p_l176_e12fe5541c_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = _WeakMap(state._heap)
        if value_7 is not None:
            raise value_7
        value_8._cell(0).value = value_12
        value_13 = None
        try:
            value_15 = local_t2p_l176_e12fe5541c_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        value_18 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde(state)
        if value_13 is not None:
            raise value_13
        value_14._cell(4).value = value_18
        value_19 = None
        try:
            value_21 = local_t2p_l176_e12fe5541c_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        if value_19 is not None:
            raise value_19
        value_20._cell(5).value = value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45(state, local_t2p_l182_cadb927072_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45 = True
    try:
        value_2 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
        return value_2
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f = True
    try:
        value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "checked", True)
        value_2 = _Cell(value_1)
        value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l243_ca8ea9adc4_5 = _Cell(value_5)
        value_7 = local_t2p_l243_ca8ea9adc4_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59(state, local_t2p_l291_5809a249c8_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59"
    if not _by_value:
        local_t2p_l291_5809a249c8_0 = local_t2p_l291_5809a249c8_0._value if not local_t2p_l291_5809a249c8_0._state else local_t2p_l291_5809a249c8_0.get()
    try:
        value_2 = local_t2p_l291_5809a249c8_0
        value_3 = _Cell(value_2)
        value_4 = _Vector([value_3], 1)
        local_t2p_l292_88a9b18506_4 = _Cell(value_4)
        value_6 = local_t2p_l292_88a9b18506_4
        value_7 = value_6
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7"
    if not _by_value:
        local_t2p_l406_d8306e591d_0 = local_t2p_l406_d8306e591d_0._value if not local_t2p_l406_d8306e591d_0._state else local_t2p_l406_d8306e591d_0.get()
        local_t2p_l407_abe4c55afc_1 = local_t2p_l407_abe4c55afc_1._value if not local_t2p_l407_abe4c55afc_1._state else local_t2p_l407_abe4c55afc_1.get()
        local_t2p_l408_0278637f05_2 = local_t2p_l408_0278637f05_2._value if not local_t2p_l408_0278637f05_2._state else local_t2p_l408_0278637f05_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7, unit_2d0000460530, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7 = True
    try:
        value_4 = local_t2p_l406_d8306e591d_0
        value_5 = local_t2p_l407_abe4c55afc_1
        value_6 = local_t2p_l408_0278637f05_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l408_0278637f05_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 1.0, True)
        value_10 = unit_2d0000460530.fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb(state, value_4, value_5, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l483_22f2ebc3d5_1 = _Cell(value_1)
        value_3 = local_t2p_l483_22f2ebc3d5_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l486_cac44bebe9_1 = _Cell(value_1)
        value_3 = local_t2p_l486_cac44bebe9_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
