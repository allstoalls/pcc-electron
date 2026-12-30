# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489 = False
def fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
        local_t2p_l27_bbe1d21ecf_1 = local_t2p_l27_bbe1d21ecf_1._value if not local_t2p_l27_bbe1d21ecf_1._state else local_t2p_l27_bbe1d21ecf_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489, unit_3d0c4d3b503e, unit_6d494b0c8e2e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489 = True
    try:
        value_3 = local_t2p_l26_3953cfda15_0
        value_4 = local_t2p_l27_bbe1d21ecf_1
        value_5 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_3, value_4, True)
        if value_5:
            value_7 = local_t2p_l26_3953cfda15_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[10].get() if value_8._addressed & (1 << 10) else value_8._fields[10])
            value_10 = local_t2p_l27_bbe1d21ecf_1
            value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_10, True)
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "label", True)
            value_6 = value_12
        else:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
            value_6 = value_13
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710 = False
def fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
        local_t2p_l38_1ba6fabe56_1 = local_t2p_l38_1ba6fabe56_1._value if not local_t2p_l38_1ba6fabe56_1._state else local_t2p_l38_1ba6fabe56_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710, unit_3d0c4d3b503e, unit_6d494b0c8e2e, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710 = True
    try:
        value_3 = local_t2p_l37_91a9f6584d_0
        value_4 = local_t2p_l38_1ba6fabe56_1
        value_5 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_3, value_4, True)
        value_6 = not (value_5)
        if value_6:
            value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
            return value_7
        else:
            pass
        value_8 = local_t2p_l37_91a9f6584d_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[10].get() if value_9._addressed & (1 << 10) else value_9._fields[10])
        value_11 = local_t2p_l38_1ba6fabe56_1
        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_10, value_11, True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "registerAccelerator", True)
        value_14 = value_13.tag
        value_15 = value_14 == 0
        if value_15:
            value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l37_91a9f6584d_0
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[10].get() if value_18._addressed & (1 << 10) else value_18._fields[10])
        value_20 = local_t2p_l38_1ba6fabe56_1
        value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_19, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "registerAccelerator", True)
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_item_9053____e46407f470 = False
def fn_t2p_rt_electron_menu_ts_item_9053____e46407f470(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_item_9053____e46407f470"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_0 = local_t2p_l60_9f8a8b22eb_0._value if not local_t2p_l60_9f8a8b22eb_0._state else local_t2p_l60_9f8a8b22eb_0.get()
        local_t2p_l61_2f58a2b6a6_1 = local_t2p_l61_2f58a2b6a6_1._value if not local_t2p_l61_2f58a2b6a6_1._state else local_t2p_l61_2f58a2b6a6_1.get()
        local_t2p_l62_b3013a9588_2 = local_t2p_l62_b3013a9588_2._value if not local_t2p_l62_b3013a9588_2._state else local_t2p_l62_b3013a9588_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_item_9053____e46407f470, unit_0b1c3bff8510, unit_2d0000460530, unit_35b2ab2ca7b5, unit_3d0c4d3b503e, unit_42844f8c6129, unit_51fda80c043a, unit_5a475095fe6b, unit_5ef36eae3f83, unit_628c875e6a60, unit_6d494b0c8e2e, unit_7b3fe7ddb961, unit_7d7329cf44ae, unit_94fcf8ebe408, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b1f6539e7382, unit_c2a8bed8a9b9, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_item_9053____e46407f470:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_9 as unit_35b2ab2ca7b5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_2 as unit_5ef36eae3f83
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_item_9053____e46407f470 = True
    try:
        value_4 = local_t2p_l62_b3013a9588_2
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_4, True)
        local_t2p_l63_db453540ac_5 = value_5
        while True:
            value_7 = local_t2p_l63_db453540ac_5
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_7, True)
            value_9 = value_8
            if not value_9:
                break
            try:
                value_10 = local_t2p_l63_db453540ac_5
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_10, True)
                local_t2p_l64_adcd6ff785_11 = value_11
                value_13 = local_t2p_l61_2f58a2b6a6_1
                value_14 = local_t2p_l64_adcd6ff785_11
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_14, True)
                value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_13, value_15, True)
                value_17 = not (value_16)
                if value_17:
                    value_18 = local_t2p_l61_2f58a2b6a6_1
                    value_19 = local_t2p_l64_adcd6ff785_11
                    value_20 = local_t2p_l62_b3013a9588_2
                    value_21 = local_t2p_l64_adcd6ff785_11
                    value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_20, value_21, True)
                    value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1(state, value_18, value_19, value_22, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_24 = local_t2p_l61_2f58a2b6a6_1
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "role", True)
        value_26 = value_25.tag
        value_27 = value_26 == 4
        value_28 = value_27
        if not value_27:
            value_29 = local_t2p_l61_2f58a2b6a6_1
            value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "role", True)
            value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee(state)
            value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_30, value_31, True)
            value_28 = value_32
        if value_28:
            value_33 = local_t2p_l61_2f58a2b6a6_1
            value_34 = local_t2p_l61_2f58a2b6a6_1
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "role", True)
            def value_36():
                def invoke():
                    return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6(state)
                def clone():
                    return value_36()
                return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6), (state, ))
            value_37 = value_36()
            value_38 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_35, "toLowerCase", value_37, True)
            value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_33, "role", value_38, True)
        else:
            pass
        value_40 = local_t2p_l61_2f58a2b6a6_1
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "submenu", True)
        local_t2p_l65_f9c133897b_41 = value_41
        value_43 = local_t2p_l61_2f58a2b6a6_1
        value_44 = local_t2p_l65_f9c133897b_41
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_44, True)
        if value_45:
            value_47 = local_t2p_l65_f9c133897b_41
            value_46 = value_47
        else:
            value_48 = local_t2p_l60_9f8a8b22eb_0
            value_49 = local_t2p_l61_2f58a2b6a6_1
            value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "role", True)
            value_51 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc(state, value_48, value_50, True)
            value_46 = value_51
        value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_43, "submenu", value_46, True)
        value_53 = local_t2p_l61_2f58a2b6a6_1
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "submenu", True)
        value_55 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_54, True)
        value_56 = not (value_55)
        value_57 = value_56
        if value_56:
            value_58 = local_t2p_l61_2f58a2b6a6_1
            value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "submenu", True)
            value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "constructor", True)
            value_61 = local_t2p_l60_9f8a8b22eb_0
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
            value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_60, value_63, True)
            value_65 = not (value_64)
            value_57 = value_65
        if value_57:
            value_66 = local_t2p_l61_2f58a2b6a6_1
            value_67 = local_t2p_l60_9f8a8b22eb_0
            if value_67 is None:
                raise PortableFault(1, None)
            value_68 = value_67._value if not value_67._state else value_67.get()
            value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
            value_70 = local_t2p_l61_2f58a2b6a6_1
            value_71 = _Cell(value_70)
            def value_72(capture0):
                def invoke():
                    return unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb(state, capture0)
                def clone():
                    value_73 = capture0._value if not capture0._state else capture0.get()
                    value_74 = _storage._copy_e18b50ad06c684(value_73, True)
                    value_75 = _Cell(value_74)
                    return value_72(value_75)
                return _Function(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb, invoke, clone, state._function_code(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb), (state, capture0,))
            value_76 = value_72(value_71)
            value_77 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_69, "buildFromTemplate", value_76, True)
            value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_66, "submenu", value_77, True)
        else:
            pass
        value_79 = local_t2p_l61_2f58a2b6a6_1
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "type", True)
        value_81 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_80, True)
        value_82 = value_81
        if value_81:
            value_83 = local_t2p_l61_2f58a2b6a6_1
            value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "submenu", True)
            value_85 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_84, True)
            value_86 = not (value_85)
            value_82 = value_86
        if value_82:
            value_87 = local_t2p_l61_2f58a2b6a6_1
            value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "submenu", True)
            value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_87, "type", value_88, True)
        else:
            pass
        value_90 = local_t2p_l61_2f58a2b6a6_1
        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "type", True)
        value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "submenu", True)
        value_93 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_91, value_92, True)
        value_94 = value_93
        if value_93:
            value_95 = local_t2p_l61_2f58a2b6a6_1
            value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_95, "submenu", True)
            value_97 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_96, True)
            value_98 = value_97
            if not value_97:
                value_99 = local_t2p_l61_2f58a2b6a6_1
                value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "submenu", True)
                value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_100, "constructor", True)
                value_102 = local_t2p_l60_9f8a8b22eb_0
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102._value if not value_102._state else value_102.get()
                value_104 = (value_103._fields[1].get() if value_103._addressed & (1 << 1) else value_103._fields[1])
                value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_101, value_104, True)
                value_106 = not (value_105)
                value_98 = value_106
            value_94 = value_98
        if value_94:
            value_107 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, "Invalid submenu", True)
            return value_107
        else:
            pass
        value_108 = local_t2p_l61_2f58a2b6a6_1
        value_109 = local_t2p_l60_9f8a8b22eb_0
        value_110 = _Cell(value_109)
        value_111 = local_t2p_l61_2f58a2b6a6_1
        value_112 = _Cell(value_111)
        def value_113(capture0, capture1):
            def invoke():
                return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b(state, capture0, capture1)
            def clone():
                value_114 = capture0._value if not capture0._state else capture0.get()
                value_115 = _Cell(value_114)
                value_116 = capture1._value if not capture1._state else capture1.get()
                value_117 = _storage._copy_e18b50ad06c684(value_116, True)
                value_118 = _Cell(value_117)
                return value_113(value_115, value_118)
            return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b), (state, capture0, capture1,))
        value_119 = value_113(value_110, value_112)
        value_120 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_108, "overrideReadOnlyProperty", value_119, True)
        value_121 = local_t2p_l61_2f58a2b6a6_1
        def value_122():
            def invoke():
                return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08(state)
            def clone():
                return value_122()
            return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08), (state, ))
        value_123 = value_122()
        value_124 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_121, "overrideReadOnlyProperty", value_123, True)
        value_125 = local_t2p_l61_2f58a2b6a6_1
        value_126 = local_t2p_l60_9f8a8b22eb_0
        value_127 = _Cell(value_126)
        value_128 = local_t2p_l61_2f58a2b6a6_1
        value_129 = _Cell(value_128)
        def value_130(capture0, capture1):
            def invoke():
                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70(state, capture0, capture1)
            def clone():
                value_131 = capture0._value if not capture0._state else capture0.get()
                value_132 = _Cell(value_131)
                value_133 = capture1._value if not capture1._state else capture1.get()
                value_134 = _storage._copy_e18b50ad06c684(value_133, True)
                value_135 = _Cell(value_134)
                return value_130(value_132, value_135)
            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70), (state, capture0, capture1,))
        value_136 = value_130(value_127, value_129)
        value_137 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_125, "overrideReadOnlyProperty", value_136, True)
        value_138 = local_t2p_l61_2f58a2b6a6_1
        def value_139():
            def invoke():
                return unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd(state)
            def clone():
                return value_139()
            return _Function(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd, invoke, clone, state._function_code(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd), (state, ))
        value_140 = value_139()
        value_141 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_138, "overrideReadOnlyProperty", value_140, True)
        value_142 = local_t2p_l61_2f58a2b6a6_1
        def value_143():
            def invoke():
                return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da(state)
            def clone():
                return value_143()
            return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da), (state, ))
        value_144 = value_143()
        value_145 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_142, "overrideProperty", value_144, True)
        value_146 = local_t2p_l61_2f58a2b6a6_1
        value_147 = local_t2p_l60_9f8a8b22eb_0
        value_148 = _Cell(value_147)
        value_149 = local_t2p_l61_2f58a2b6a6_1
        value_150 = _Cell(value_149)
        def value_151(capture0, capture1):
            def invoke():
                return fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4(state, capture0, capture1)
            def clone():
                value_152 = capture0._value if not capture0._state else capture0.get()
                value_153 = _Cell(value_152)
                value_154 = capture1._value if not capture1._state else capture1.get()
                value_155 = _storage._copy_e18b50ad06c684(value_154, True)
                value_156 = _Cell(value_155)
                return value_151(value_153, value_156)
            return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4), (state, capture0, capture1,))
        value_157 = value_151(value_148, value_150)
        value_158 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_146, "overrideProperty", value_157, True)
        value_159 = _Cell("accessibilityLabel")
        value_160 = _Cell("sublabel")
        value_161 = _Cell("toolTip")
        value_162 = _Vector([value_159, value_160, value_161], 3)
        local_t2p_l66_5e235f308e_162 = _Cell(value_162)
        value_164 = local_t2p_l66_5e235f308e_162
        value_165 = value_164
        local_t2p_l67_c324e1f797_165 = value_165
        local_t2p_l68_7c1e8a52bd_166 = 0.0
        while True:
            value_168 = local_t2p_l68_7c1e8a52bd_166
            value_169 = local_t2p_l67_c324e1f797_165
            if value_169 is None:
                raise PortableFault(1, None)
            value_170 = value_169._value if not value_169._state else value_169.get()
            value_171 = len(value_170.cells)
            value_172 = int(value_171) & ((1 << 64) - 1)
            value_173 = float(value_172)
            value_174 = value_168 < value_173
            value_175 = value_174
            if not value_175:
                break
            try:
                value_176 = local_t2p_l67_c324e1f797_165
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176._value if not value_176._state else value_176.get()
                value_178 = local_t2p_l68_7c1e8a52bd_166
                value_179 = value_178
                if math.isnan(value_179):
                    value_179 = 0
                elif math.isinf(value_179):
                    value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                else:
                    value_179 = int(value_179)
                value_180 = int(value_179) & ((1 << 64) - 1)
                if value_180 < 0 or value_180 >= len(value_177.cells):
                    raise PortableFault(1, None)
                value_181 = value_177.cells[value_180]
                value_181 = value_181._value if not value_181._state else value_181.get()
                local_t2p_l69_b7c6e616fa_181 = value_181
                value_183 = local_t2p_l61_2f58a2b6a6_1
                value_184 = local_t2p_l69_b7c6e616fa_181
                value_185 = _Cell(value_184)
                def value_186(capture0):
                    def invoke():
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97(state, capture0)
                    def clone():
                        value_187 = capture0._value if not capture0._state else capture0.get()
                        value_188 = _Cell(value_187)
                        return value_186(value_188)
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97), (state, capture0,))
                value_189 = value_186(value_185)
                value_190 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_183, "overrideProperty", value_189, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_191 = local_t2p_l68_7c1e8a52bd_166
                value_192 = value_191 + 1.0
                local_t2p_l68_7c1e8a52bd_166 = value_192
            except _Continue:
                continue
            except _Break:
                break
        value_193 = local_t2p_l61_2f58a2b6a6_1
        def value_194():
            def invoke():
                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4(state)
            def clone():
                return value_194()
            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4), (state, ))
        value_195 = value_194()
        value_196 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_193, "overrideProperty", value_195, True)
        value_197 = local_t2p_l61_2f58a2b6a6_1
        def value_198():
            def invoke():
                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1(state)
            def clone():
                return value_198()
            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1), (state, ))
        value_199 = value_198()
        value_200 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_197, "overrideProperty", value_199, True)
        value_201 = local_t2p_l61_2f58a2b6a6_1
        def value_202():
            def invoke():
                return unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f(state)
            def clone():
                return value_202()
            return _Function(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f, invoke, clone, state._function_code(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f), (state, ))
        value_203 = value_202()
        value_204 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_201, "overrideProperty", value_203, True)
        value_205 = local_t2p_l61_2f58a2b6a6_1
        def value_206():
            def invoke():
                return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd(state)
            def clone():
                return value_206()
            return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd), (state, ))
        value_207 = value_206()
        value_208 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_205, "overrideProperty", value_207, True)
        value_209 = local_t2p_l61_2f58a2b6a6_1
        value_210 = local_t2p_l60_9f8a8b22eb_0
        value_211 = _Cell(value_210)
        value_212 = local_t2p_l61_2f58a2b6a6_1
        value_213 = _Cell(value_212)
        def value_214(capture0, capture1):
            def invoke():
                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1(state, capture0, capture1)
            def clone():
                value_215 = capture0._value if not capture0._state else capture0.get()
                value_216 = _Cell(value_215)
                value_217 = capture1._value if not capture1._state else capture1.get()
                value_218 = _storage._copy_e18b50ad06c684(value_217, True)
                value_219 = _Cell(value_218)
                return value_214(value_216, value_219)
            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1), (state, capture0, capture1,))
        value_220 = value_214(value_211, value_213)
        value_221 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_209, "overrideProperty", value_220, True)
        value_222 = local_t2p_l62_b3013a9588_2
        value_223 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_222, "badge", True)
        value_224 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e(state, value_223, True)
        value_225 = local_t2p_l62_b3013a9588_2
        value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_225, "badge", True)
        local_t2p_l70_df915044d4_226 = _Cell(value_226)
        value_228 = local_t2p_l70_df915044d4_226._value if not local_t2p_l70_df915044d4_226._state else local_t2p_l70_df915044d4_226.get()
        value_229 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_228, True)
        if value_229:
            value_230 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            local_t2p_l70_df915044d4_226._value = value_230
            local_t2p_l70_df915044d4_226._state = 0
        else:
            pass
        value_231 = local_t2p_l61_2f58a2b6a6_1
        value_232 = _Cell("get")
        value_233 = _Cell("set")
        value_234 = _Cell("enumerable")
        value_235 = _Vector([value_232, value_233, value_234], 3)
        local_t2p_l71_410ee583b3_235 = _Cell(value_235)
        value_237 = local_t2p_l71_410ee583b3_235
        value_238 = value_237
        value_239 = local_t2p_l70_df915044d4_226
        value_240 = _Cell(value_239)
        def value_241(capture0):
            def invoke(argument1, argument2):
                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_242 = capture0._value if not capture0._state else capture0.get()
                value_243 = _Cell(value_242)
                return value_241(value_243)
            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816), (state, capture0,))
        value_244 = value_241(value_240)
        value_245 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, "get", 0.0, "()=>t", value_244, True)
        value_246 = _Cell(value_245)
        value_247 = local_t2p_l61_2f58a2b6a6_1
        value_248 = _Cell(value_247)
        value_249 = local_t2p_l70_df915044d4_226
        value_250 = _Cell(value_249)
        def value_251(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_252 = capture0._value if not capture0._state else capture0.get()
                value_253 = _storage._copy_e18b50ad06c684(value_252, True)
                value_254 = _Cell(value_253)
                value_255 = capture1._value if not capture1._state else capture1.get()
                value_256 = _Cell(value_255)
                return value_251(value_254, value_256)
            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073), (state, capture0, capture1,))
        value_257 = value_251(value_248, value_250)
        value_258 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, "set", 1.0, "e=>{if(validateBadge(e),t=e??void 0,this.menu){const e=this.menu.getIndexOfCommandId(this.commandId);-1!==e&&this.menu.setBadge(e,t??null)}}", value_257, True)
        value_259 = _Cell(value_258)
        value_260 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
        value_261 = _Cell(value_260)
        value_262 = _Vector([value_246, value_259, value_261], 3)
        local_t2p_l72_8a8b358134_262 = _Cell(value_262)
        value_264 = local_t2p_l72_8a8b358134_262
        value_265 = value_264
        value_266 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_238, value_265, True)
        value_267 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_231, "badge", value_266, True)
        value_268 = local_t2p_l60_9f8a8b22eb_0
        if value_268 is None:
            raise PortableFault(1, None)
        value_269 = value_268._value if not value_268._state else value_268.get()
        value_270 = (value_269._fields[2].get() if value_269._addressed & (1 << 2) else value_269._fields[2])
        value_271 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_270, "types", True)
        value_272 = local_t2p_l61_2f58a2b6a6_1
        value_273 = _Cell(value_272)
        def value_274(capture0):
            def invoke():
                return fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d(state, capture0)
            def clone():
                value_275 = capture0._value if not capture0._state else capture0.get()
                value_276 = _storage._copy_e18b50ad06c684(value_275, True)
                value_277 = _Cell(value_276)
                return value_274(value_277)
            return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d), (state, capture0,))
        value_278 = value_274(value_273)
        value_279 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_271, "includes", value_278, True)
        value_280 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_279, True)
        value_281 = not (value_280)
        if value_281:
            value_282 = local_t2p_l61_2f58a2b6a6_1
            value_283 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_282, "type", True)
            value_284 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_283, True)
            value_285 = "Unknown menu item type: " + value_284
            value_286 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, value_285, True)
            return value_286
        else:
            pass
        value_287 = local_t2p_l61_2f58a2b6a6_1
        value_288 = local_t2p_l60_9f8a8b22eb_0
        value_289 = _Cell(value_288)
        def value_290(capture0):
            def invoke():
                return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18(state, capture0)
            def clone():
                value_291 = capture0._value if not capture0._state else capture0.get()
                value_292 = _Cell(value_291)
                return value_290(value_292)
            return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18), (state, capture0,))
        value_293 = value_290(value_289)
        value_294 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_287, "overrideReadOnlyProperty", value_293, True)
        value_295 = local_t2p_l61_2f58a2b6a6_1
        value_296 = _Cell("get")
        value_297 = _Cell("enumerable")
        value_298 = _Vector([value_296, value_297], 2)
        local_t2p_l73_0c46b7f83c_298 = _Cell(value_298)
        value_300 = local_t2p_l73_0c46b7f83c_298
        value_301 = value_300
        value_302 = local_t2p_l61_2f58a2b6a6_1
        value_303 = _Cell(value_302)
        def value_304(capture0):
            def invoke(argument1, argument2):
                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_305 = capture0._value if not capture0._state else capture0.get()
                value_306 = _storage._copy_e18b50ad06c684(value_305, True)
                value_307 = _Cell(value_306)
                return value_304(value_307)
            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034), (state, capture0,))
        value_308 = value_304(value_303)
        value_309 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, "get", 0.0, "()=>\"darwin\"!==process.platform?null:this.menu?this.menu._getUserAcceleratorAt(this.commandId):null", value_308, True)
        value_310 = _Cell(value_309)
        value_311 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
        value_312 = _Cell(value_311)
        value_313 = _Vector([value_310, value_312], 2)
        local_t2p_l74_dfd2936577_313 = _Cell(value_313)
        value_315 = local_t2p_l74_dfd2936577_313
        value_316 = value_315
        value_317 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_301, value_316, True)
        value_318 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_295, "userAccelerator", value_317, True)
        value_319 = local_t2p_l62_b3013a9588_2
        value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_319, "click", True)
        local_t2p_l75_8904cfc5f1_320 = value_320
        value_322 = local_t2p_l61_2f58a2b6a6_1
        value_323 = local_t2p_l60_9f8a8b22eb_0
        value_324 = _Cell(value_323)
        value_325 = local_t2p_l61_2f58a2b6a6_1
        value_326 = _Cell(value_325)
        value_327 = local_t2p_l75_8904cfc5f1_320
        value_328 = _Cell(value_327)
        def value_329(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_330 = capture0._value if not capture0._state else capture0.get()
                value_331 = _Cell(value_330)
                value_332 = capture1._value if not capture1._state else capture1.get()
                value_333 = _storage._copy_e18b50ad06c684(value_332, True)
                value_334 = _Cell(value_333)
                value_335 = capture2._value if not capture2._state else capture2.get()
                value_336 = _storage._copy_e18b50ad06c684(value_335, True)
                value_337 = _Cell(value_336)
                return value_329(value_331, value_334, value_337)
            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005), (state, capture0, capture1, capture2,))
        value_338 = value_329(value_324, value_326, value_328)
        value_339 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, "", 3.0, "(e,r,s)=>{o.shouldOverrideCheckStatus(this.role)||\"checkbox\"!==this.type&&\"radio\"!==this.type||(this.checked=!this.checked),o.execute(this.role,r,s)||(\"function\"==typeof t?t(this,r,e):\"string\"==typeof this.selector&&\"darwin\"===process.platform&&n.Menu.sendActionToFirstResponder(this.selector))}", value_338, True)
        value_340 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_322, "click", value_339, True)
        value_341 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_341
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b = False
def fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b"
    if not _by_value:
        local_t2p_l95_83189293b8_0 = local_t2p_l95_83189293b8_0._value if not local_t2p_l95_83189293b8_0._state else local_t2p_l95_83189293b8_0.get()
        local_t2p_l96_15cb31a92e_1 = local_t2p_l96_15cb31a92e_1._value if not local_t2p_l96_15cb31a92e_1._state else local_t2p_l96_15cb31a92e_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b, unit_628c875e6a60, unit_6d494b0c8e2e, unit_73e301235121, unit_76da72ea933b, unit_7b3fe7ddb961, unit_7d7329cf44ae, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bc6881a8b4aa, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b = True
    try:
        value_3 = local_t2p_l95_83189293b8_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
        value_6 = local_t2p_l96_15cb31a92e_1
        value_7 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_5, value_6, True)
        value_8 = local_t2p_l96_15cb31a92e_1
        value_9 = unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_array_2987____0a46696450(state, value_8, True)
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Invalid template for Menu: Menu template must be an array", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l96_15cb31a92e_1
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "length", True)
        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_13, True)
        local_t2p_l97_710aa6b62f_14 = value_14
        local_t2p_l98_fb80d8a83a_15 = 0.0
        while True:
            value_17 = local_t2p_l98_fb80d8a83a_15
            value_18 = local_t2p_l97_710aa6b62f_14
            value_19 = value_17 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l96_15cb31a92e_1
                value_22 = local_t2p_l98_fb80d8a83a_15
                local_t2p_l99_92f082e013_22 = value_22
                value_24 = local_t2p_l99_92f082e013_22
                value_25 = value_24 == 0.0
                if value_25:
                    value_26 = "0"
                else:
                    value_27 = local_t2p_l99_92f082e013_22
                    value_28 = _t2p_float_text(value_27, 64, "Decimal")
                    value_26 = value_28
                value_29 = value_26
                value_30 = "" + value_29
                value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_21, value_30, True)
                if value_31:
                    value_32 = local_t2p_l96_15cb31a92e_1
                    value_33 = local_t2p_l98_fb80d8a83a_15
                    value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_32, value_33, True)
                    local_t2p_l100_b145b592de_34 = value_34
                    value_36 = local_t2p_l100_b145b592de_34
                    value_37 = value_36.tag
                    value_38 = value_37 != 7
                    value_39 = value_38
                    if not value_38:
                        value_40 = local_t2p_l100_b145b592de_34
                        value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_40, True)
                        value_42 = value_41 != "object"
                        value_39 = value_42
                    value_43 = value_39
                    if not value_39:
                        value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                        value_45 = local_t2p_l100_b145b592de_34
                        value_46 = _Cell(value_45)
                        def value_47(capture0):
                            def invoke():
                                return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd(state, capture0)
                            def clone():
                                value_48 = capture0._value if not capture0._state else capture0.get()
                                value_49 = _storage._copy_e18b50ad06c684(value_48, True)
                                value_50 = _Cell(value_49)
                                return value_47(value_50)
                            return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd), (state, capture0,))
                        value_51 = value_47(value_46)
                        value_52 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_44, "hasOwn", value_51, True)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
                        value_54 = not (value_53)
                        value_55 = value_54
                        if value_54:
                            value_56 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                            value_57 = local_t2p_l100_b145b592de_34
                            value_58 = _Cell(value_57)
                            def value_59(capture0):
                                def invoke():
                                    return unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966(state, capture0)
                                def clone():
                                    value_60 = capture0._value if not capture0._state else capture0.get()
                                    value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                                    value_62 = _Cell(value_61)
                                    return value_59(value_62)
                                return _Function(unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966, invoke, clone, state._function_code(unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966), (state, capture0,))
                            value_63 = value_59(value_58)
                            value_64 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_56, "hasOwn", value_63, True)
                            value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_64, True)
                            value_66 = not (value_65)
                            value_55 = value_66
                        value_67 = value_55
                        if value_55:
                            value_68 = local_t2p_l100_b145b592de_34
                            value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "type", True)
                            value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "separator", True)
                            value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_69, value_70, True)
                            value_72 = not (value_71)
                            value_67 = value_72
                        value_43 = value_67
                    if value_43:
                        value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Invalid template for MenuItem: must have at least one of label, role or type", True)
                        return value_73
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_74 = local_t2p_l98_fb80d8a83a_15
                value_75 = value_74 + 1.0
                local_t2p_l98_fb80d8a83a_15 = value_75
            except _Continue:
                continue
            except _Break:
                break
        value_76 = local_t2p_l95_83189293b8_0
        if value_76 is None:
            raise PortableFault(1, None)
        value_77 = value_76._value if not value_76._state else value_76.get()
        value_78 = (value_77._fields[11].get() if value_77._addressed & (1 << 11) else value_77._fields[11])
        value_79 = local_t2p_l95_83189293b8_0
        if value_79 is None:
            raise PortableFault(1, None)
        value_80 = value_79._value if not value_79._state else value_79.get()
        value_81 = (value_80._fields[11].get() if value_80._addressed & (1 << 11) else value_80._fields[11])
        value_82 = local_t2p_l96_15cb31a92e_1
        value_83 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e(state, value_81, value_82, True)
        value_84 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1(state, value_78, value_83, True)
        local_t2p_l101_11840e347f_84 = value_84
        value_86 = local_t2p_l95_83189293b8_0
        if value_86 is None:
            raise PortableFault(1, None)
        value_87 = value_86._value if not value_86._state else value_86.get()
        value_88 = (value_87._fields[1].get() if value_87._addressed & (1 << 1) else value_87._fields[1])
        value_89 = _Vector([], 0)
        local_t2p_l102_cfdbf1cea5_89 = _Cell(value_89)
        value_91 = local_t2p_l102_cfdbf1cea5_89
        value_92 = value_91
        value_93 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_88, value_92, True)
        local_t2p_l103_c6600a5705_93 = value_93
        value_95 = local_t2p_l101_11840e347f_84
        value_96 = local_t2p_l95_83189293b8_0
        value_97 = _Cell(value_96)
        value_98 = local_t2p_l103_c6600a5705_93
        value_99 = _Cell(value_98)
        def value_100(capture0, capture1):
            def invoke(argument2):
                return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_101 = capture0._value if not capture0._state else capture0.get()
                value_102 = _Cell(value_101)
                value_103 = capture1._value if not capture1._state else capture1.get()
                value_104 = _storage._copy_e18b50ad06c684(value_103, True)
                value_105 = _Cell(value_104)
                return value_100(value_102, value_105)
            return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4), (state, capture0, capture1,))
        value_106 = value_100(value_97, value_99)
        value_107 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_95, value_106, True)
        value_108 = local_t2p_l103_c6600a5705_93
        return value_108
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b = False
def fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b"
    if not _by_value:
        local_t2p_l121_e79894b9e9_0 = local_t2p_l121_e79894b9e9_0._value if not local_t2p_l121_e79894b9e9_0._state else local_t2p_l121_e79894b9e9_0.get()
        local_t2p_l122_6062ad4e09_1 = local_t2p_l122_6062ad4e09_1._value if not local_t2p_l122_6062ad4e09_1._state else local_t2p_l122_6062ad4e09_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b, unit_628c875e6a60, unit_7d7329cf44ae, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b = True
    try:
        value_3 = local_t2p_l121_e79894b9e9_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[12].get() if value_4._addressed & (1 << 12) else value_4._fields[12])
        value_6 = not (value_5)
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron Menu owner has retired", True)
            return value_7
        else:
            pass
        value_8 = local_t2p_l121_e79894b9e9_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = local_t2p_l122_6062ad4e09_1
        if value_12 is None:
            raise PortableFault(1, None)
        value_14 = value_12.invoke(value_13)
        value_15 = local_t2p_l122_6062ad4e09_1
        value_16 = value_15.tag
        value_17 = value_16 == 7
        if value_17:
            value_18 = local_t2p_l121_e79894b9e9_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
            value_21 = local_t2p_l122_6062ad4e09_1
            if value_21.tag != 7:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            if not isinstance(value_20, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_20.check(state._heap, value_22, 1, "t2p: invalid weak-table handle")
            value_20.set_entry(value_22, True)
        else:
            pass
        value_23 = local_t2p_l122_6062ad4e09_1
        def value_24():
            def invoke():
                return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589(state)
            def clone():
                return value_24()
            return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589), (state, ))
        value_25 = value_24()
        value_26 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_23, "_init", value_25, True)
        value_27 = local_t2p_l122_6062ad4e09_1
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643, unit_628c875e6a60, unit_6d494b0c8e2e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643 = True
    try:
        def value_1():
            def invoke(argument0, argument1):
                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634), (state, ))
        value_2 = value_1()
        value_3 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, "", 1.0, "e=>null!=e", value_2, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l207_f203ca8f52_5 = _Cell(value_5)
        value_7 = local_t2p_l207_f203ca8f52_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_82_489232bc14(state, local_t2p_l220_e44eb8cb0e_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_82_489232bc14"
    if not _by_value:
        local_t2p_l220_e44eb8cb0e_0 = local_t2p_l220_e44eb8cb0e_0._value if not local_t2p_l220_e44eb8cb0e_0._state else local_t2p_l220_e44eb8cb0e_0.get()
    try:
        value_2 = local_t2p_l220_e44eb8cb0e_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l221_d6c300ab65_5 = _Cell(value_5)
        value_7 = local_t2p_l221_d6c300ab65_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4(state, local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4"
    if not _by_value:
        local_t2p_l236_fe30b3e5b5_0 = local_t2p_l236_fe30b3e5b5_0._value if not local_t2p_l236_fe30b3e5b5_0._state else local_t2p_l236_fe30b3e5b5_0.get()
        local_t2p_l237_c486ecb3d7_1 = local_t2p_l237_c486ecb3d7_1._value if not local_t2p_l237_c486ecb3d7_1._state else local_t2p_l237_c486ecb3d7_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "label", True)
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l236_fe30b3e5b5_0
        value_6 = local_t2p_l237_c486ecb3d7_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "role", True)
        value_8 = fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489(state, value_5, value_7, True)
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_4, value_9], 2)
        local_t2p_l238_82cc8a8f4f_10 = _Cell(value_10)
        value_12 = local_t2p_l238_82cc8a8f4f_10
        value_13 = value_12
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786(state, local_t2p_l251_ee109d0e5e_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786"
    if not _by_value:
        local_t2p_l251_ee109d0e5e_0 = local_t2p_l251_ee109d0e5e_0._value if not local_t2p_l251_ee109d0e5e_0._state else local_t2p_l251_ee109d0e5e_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786 = True
    try:
        value_2 = local_t2p_l251_ee109d0e5e_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "commandId", True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l252_8ef0626be3_5 = _Cell(value_5)
        value_7 = local_t2p_l252_8ef0626be3_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d(state, local_t2p_l262_1a84a42345_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d"
    if not _by_value:
        local_t2p_l262_1a84a42345_0 = local_t2p_l262_1a84a42345_0._value if not local_t2p_l262_1a84a42345_0._state else local_t2p_l262_1a84a42345_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d = True
    try:
        value_2 = local_t2p_l262_1a84a42345_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "type", True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l263_8a9df07565_5 = _Cell(value_5)
        value_7 = local_t2p_l263_8a9df07565_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a(state, local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1, local_t2p_l306_e215249c92_2, local_t2p_l307_165bfd6498_3, local_t2p_l308_3e54626ab3_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a"
    if not _by_value:
        local_t2p_l304_f7bf752b09_0 = local_t2p_l304_f7bf752b09_0._value if not local_t2p_l304_f7bf752b09_0._state else local_t2p_l304_f7bf752b09_0.get()
        local_t2p_l305_b60955803d_1 = local_t2p_l305_b60955803d_1._value if not local_t2p_l305_b60955803d_1._state else local_t2p_l305_b60955803d_1.get()
        local_t2p_l306_e215249c92_2 = local_t2p_l306_e215249c92_2._value if not local_t2p_l306_e215249c92_2._state else local_t2p_l306_e215249c92_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a, unit_3d0c4d3b503e, unit_48c1dcfe8c6f, unit_628c875e6a60, unit_76da72ea933b, unit_a3f5c78ce292, unit_bc6881a8b4aa, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a = True
    try:
        value_6 = local_t2p_l305_b60955803d_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "groupsMap", True)
        value_8 = local_t2p_l306_e215249c92_2
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "groupId", True)
        value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_7, value_9, True)
        value_11 = local_t2p_l304_f7bf752b09_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l306_e215249c92_2
        value_14 = _Cell(value_13)
        def value_15(capture0, capture1):
            def invoke(argument2):
                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                return value_15(value_17, value_20)
            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73), (state, capture0, capture1,))
        value_21 = value_15(value_12, value_14)
        value_22 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_10, value_21, True)
        value_23 = local_t2p_l304_f7bf752b09_0
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[8].get() if value_24._addressed & (1 << 8) else value_24._fields[8])
        value_26 = local_t2p_l306_e215249c92_2
        value_27 = _Cell(value_26)
        def value_28(capture0):
            def invoke():
                return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705(state, capture0)
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                return value_28(value_31)
            return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705), (state, capture0,))
        value_32 = value_28(value_27)
        value_33 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_25, "set", value_32, True)
        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a(state, local_t2p_l423_fc274b76e1_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a"
    if not _by_value:
        local_t2p_l423_fc274b76e1_0 = local_t2p_l423_fc274b76e1_0._value if not local_t2p_l423_fc274b76e1_0._state else local_t2p_l423_fc274b76e1_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a = True
    try:
        value_2 = local_t2p_l423_fc274b76e1_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "groupsMap", True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l424_7b20a309d4_5 = _Cell(value_5)
        value_7 = local_t2p_l424_7b20a309d4_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79(state, local_t2p_l447_55e12650b7_0, local_t2p_l448_5962b1b3fa_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79"
    if not _by_value:
        local_t2p_l447_55e12650b7_0 = local_t2p_l447_55e12650b7_0._value if not local_t2p_l447_55e12650b7_0._state else local_t2p_l447_55e12650b7_0.get()
        local_t2p_l448_5962b1b3fa_1 = local_t2p_l448_5962b1b3fa_1._value if not local_t2p_l448_5962b1b3fa_1._state else local_t2p_l448_5962b1b3fa_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79, unit_51fda80c043a, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79 = True
    try:
        value_3 = local_t2p_l447_55e12650b7_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
        value_8 = local_t2p_l448_5962b1b3fa_1
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        if value_7 is None:
            raise PortableFault(1, None)
        value_10 = value_7.invoke(value_9)
        if value_10:
            value_12 = local_t2p_l448_5962b1b3fa_1
            value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
            value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "id", True)
            value_11 = value_14
        else:
            value_15 = -(1.0)
            value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_15, True)
            value_11 = value_16
        value_17 = _Cell(value_11)
        value_18 = _Vector([value_17], 1)
        local_t2p_l449_a4336b834a_18 = _Cell(value_18)
        value_20 = local_t2p_l449_a4336b834a_18
        value_21 = value_20
        return value_21
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l485_5c45851d91_1 = _Cell(value_1)
        value_3 = local_t2p_l485_5c45851d91_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
