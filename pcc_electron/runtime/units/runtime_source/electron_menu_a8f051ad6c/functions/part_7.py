# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552 = False
def fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, local_t2p_l13001_89a7cc628a_0, local_t2p_l13002_97e4f68b27_1, local_t2p_l13003_c014b731c6_2) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552"
    global _linked_fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552, unit_51fda80c043a, unit_628c875e6a60, unit_76da72ea933b
    if not _linked_fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        _linked_fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552 = True
    with state._heap.frame(state, (local_t2p_l13001_89a7cc628a_0, local_t2p_l13002_97e4f68b27_1, local_t2p_l13003_c014b731c6_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6(state)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("defineProperty")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l13001_89a7cc628a_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13002_97e4f68b27_1.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l13003_c014b731c6_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0, capture1, capture2):
                    def invoke():
                        return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3(state, capture0, capture1, capture2)
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _storage._copy_37f69ecb266d05(value_16, True)
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture2.get()
                        value_22 = _storage._copy_37f69ecb266d05(value_21, True)
                        value_23 = _Cell(value_22)
                        return value_15(value_18, value_20, value_23)
                    return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3), (state, capture0, capture1, capture2,))
                value_24 = _roots.keep(value_15(value_9, value_11, value_14))
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_5, value_6, value_25)
                _roots.operands[-1].append(value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e = False
def fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e(state, local_t2p_l13010_90c16137b3_0) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e"
    global _linked_fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e, unit_232313f05355, unit_42844f8c6129, unit_628c875e6a60, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_94fcf8ebe408, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_c88a2e835aed, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e = True
    with state._heap.frame(state, (local_t2p_l13010_90c16137b3_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13010_90c16137b3_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_4)
                if value_5:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l13010_90c16137b3_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_8)
                value_10 = value_9 != "object"
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("badge must be a MenuItemBadge object")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_11)
                        _roots.operands[-1].append(value_12)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l13010_90c16137b3_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("type")
                _roots.operands[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l13011_06924cf5d9_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = local_t2p_l13011_06924cf5d9_17.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_21)
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("none")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l13011_06924cf5d9_17.value = _storage._store_37f69ecb266d05(local_t2p_l13011_06924cf5d9_17.value, value_24)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_25 = []
                        for value_26 in (
                            ("alerts",),
                            ("updates",),
                            ("new-items",),
                            ("none",),
                        ):
                            value_27 = _Cell(value_26[0])
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_25.append(value_29)
                        value_30 = _roots.keep(_Vector(value_25, 4))
                        local_t2p_l13012_72f86d64f3_30 = _roots.bind(_Cell(value_30))
                    value_32 = _roots.keep(local_t2p_l13012_72f86d64f3_30)
                    value_33 = _roots.keep(value_32)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_34)
                _roots.operands[-1].append(value_35)
                local_t2p_l13013_6bb334d59a_35 = _roots.bind(_Cell(value_35))
            with _roots.heap.statement_context:
                value_37 = local_t2p_l13013_6bb334d59a_35.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell("includes")
                _roots.operands[-1].append(value_40)
                value_41 = _roots.keep(local_t2p_l13011_06924cf5d9_17)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43(capture0):
                    def invoke():
                        return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_82_489232bc14(state, capture0)
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _Cell(value_44)
                        return value_43(value_45)
                    return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_82_489232bc14, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_82_489232bc14), (state, capture0,))
                value_46 = _roots.keep(value_43(value_42))
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_39, value_40, value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_49)
                value_51 = _roots.keep(not (value_50))
                if value_51:
                    with _roots.heap.statement_context:
                        value_52 = local_t2p_l13011_06924cf5d9_17.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_54)
                        value_56 = "Invalid badge type '" + value_55
                        value_57 = value_56 + "': must be one of alerts, updates, new-items, none"
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_58)
                        _roots.operands[-1].append(value_59)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_60 = local_t2p_l13011_06924cf5d9_17.get()
                _roots.operands[-1].append(value_60)
                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = _Cell("none")
                _roots.operands[-1].append(value_63)
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_63)
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_62, value_65)
                if value_66:
                    with _roots.heap.statement_context:
                        value_67 = local_t2p_l13010_90c16137b3_0.get()
                        _roots.operands[-1].append(value_67)
                        value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell("content")
                        _roots.operands[-1].append(value_70)
                        value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_69, value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = value_71.tag
                        value_73 = value_72 != 4
                        if value_73:
                            with _roots.heap.statement_context:
                                value_74 = _Cell("badge.content must be a string when badge.type is 'none'")
                                _roots.operands[-1].append(value_74)
                                value_75 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_74)
                                _roots.operands[-1].append(value_75)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_76 = local_t2p_l13010_90c16137b3_0.get()
                        _roots.operands[-1].append(value_76)
                        value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = _Cell("count")
                        _roots.operands[-1].append(value_79)
                        value_80 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_78, value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_81)
                        value_83 = _roots.keep(not (value_82))
                        if value_83:
                            with _roots.heap.statement_context:
                                value_84 = _Cell("badge.count cannot be used when badge.type is 'none'")
                                _roots.operands[-1].append(value_84)
                                value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_84)
                                _roots.operands[-1].append(value_85)
                        else:
                            pass
                else:
                    with _roots.heap.statement_context:
                        value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumberGlobal_279877____87da951b25(state)
                        _roots.operands[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _roots.operands[-1].append(value_87)
                        value_88 = _Cell("isInteger")
                        _roots.operands[-1].append(value_88)
                        value_89 = local_t2p_l13010_90c16137b3_0.get()
                        _roots.operands[-1].append(value_89)
                        value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                        _roots.operands[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _roots.operands[-1].append(value_91)
                        def value_92(capture0):
                            def invoke():
                                return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae(state, capture0)
                            def clone():
                                value_93 = capture0.get()
                                value_94 = _storage._copy_37f69ecb266d05(value_93, True)
                                value_95 = _Cell(value_94)
                                return value_92(value_95)
                            return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae), (state, capture0,))
                        value_96 = _roots.keep(value_92(value_91))
                        value_97 = _Cell(value_96)
                        _roots.operands[-1].append(value_97)
                        value_98 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_87, value_88, value_97)
                        _roots.operands[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _roots.operands[-1].append(value_99)
                        value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_99)
                        value_101 = _roots.keep(not (value_100))
                        value_102 = value_101
                        if not value_101:
                            value_103 = local_t2p_l13010_90c16137b3_0.get()
                            _roots.operands[-1].append(value_103)
                            value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                            _roots.operands[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _roots.operands[-1].append(value_105)
                            value_106 = _Cell("count")
                            _roots.operands[-1].append(value_106)
                            value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_105, value_106)
                            _roots.operands[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _roots.operands[-1].append(value_108)
                            value_109 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_108)
                            value_110 = value_109 < 0.0
                            value_102 = value_110
                        if value_102:
                            with _roots.heap.statement_context:
                                value_111 = local_t2p_l13011_06924cf5d9_17.get()
                                _roots.operands[-1].append(value_111)
                                value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                                _roots.operands[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _roots.operands[-1].append(value_113)
                                value_114 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_113)
                                value_115 = "badge.count must be a non-negative integer when badge.type is '" + value_114
                                value_116 = value_115 + "'"
                                value_117 = _Cell(value_116)
                                _roots.operands[-1].append(value_117)
                                value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_117)
                                _roots.operands[-1].append(value_118)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_119 = local_t2p_l13010_90c16137b3_0.get()
                        _roots.operands[-1].append(value_119)
                        value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                        _roots.operands[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _roots.operands[-1].append(value_121)
                        value_122 = _Cell("content")
                        _roots.operands[-1].append(value_122)
                        value_123 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_121, value_122)
                        _roots.operands[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _roots.operands[-1].append(value_124)
                        value_125 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_124)
                        value_126 = _roots.keep(not (value_125))
                        if value_126:
                            with _roots.heap.statement_context:
                                value_127 = _Cell("badge.content can only be used when badge.type is 'none'")
                                _roots.operands[-1].append(value_127)
                                value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_127)
                                _roots.operands[-1].append(value_128)
                        else:
                            pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1 = False
def fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, local_t2p_l13070_2e23246e7e_0, local_t2p_l13071_f6af60eee3_1, local_t2p_l13072_1c96b07162_2, local_t2p_l13073_62e3855818_3, local_t2p_l13074_f55ec5350e_4) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1"
    global _linked_fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1, unit_51fda80c043a, unit_b1f6539e7382
    if not _linked_fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        _linked_fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1 = True
    with state._heap.frame(state, (local_t2p_l13070_2e23246e7e_0, local_t2p_l13071_f6af60eee3_1, local_t2p_l13072_1c96b07162_2, local_t2p_l13073_62e3855818_3, local_t2p_l13074_f55ec5350e_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l13071_f6af60eee3_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l13072_1c96b07162_2.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l13070_2e23246e7e_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l13073_62e3855818_3.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l13074_f55ec5350e_4.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a(state, value_12, value_14, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_8, value_10, value_18)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5(state, local_t2p_l13147_d940ea9834_0, local_t2p_l13148_99604c531b_1, local_t2p_l13149_d881341482_2, local_t2p_l13150_04bc5d2af6_3, local_t2p_l13151_0f70127c34_4, local_t2p_l13152_a7145bc8f8_5):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5 = True
    with state._heap.frame(state, (local_t2p_l13147_d940ea9834_0, local_t2p_l13148_99604c531b_1, local_t2p_l13149_d881341482_2, local_t2p_l13150_04bc5d2af6_3, local_t2p_l13151_0f70127c34_4, local_t2p_l13152_a7145bc8f8_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l13147_d940ea9834_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[12].get() if value_8._addressed & (1 << 12) else value_8._fields[12])
                value_10 = _roots.keep(not (value_9))
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("t2p: Electron Menu owner has retired")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_11)
                        _roots.operands[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l13148_99604c531b_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l13151_0f70127c34_4.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l13152_a7145bc8f8_5.get()
                _roots.operands[-1].append(value_16)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_17 = value_13.invoke(value_15, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02(state, local_t2p_l13169_a9264f8760_0, local_t2p_l13170_29617818ba_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02, unit_94fcf8ebe408, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02 = True
    with state._heap.frame(state, (local_t2p_l13169_a9264f8760_0, local_t2p_l13170_29617818ba_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13169_a9264f8760_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13170_29617818ba_1.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Cell("enumerable")
                                value_10 = _Cell("writable")
                                value_11 = _Cell("value")
                                value_12 = _Vector([value_9, value_10, value_11], 3)
                                local_t2p_l13171_ec244ab578_12 = _roots.bind(_Cell(value_12))
                            finally:
                                _roots.heap.poll()
                            value_14 = _roots.keep(local_t2p_l13171_ec244ab578_12)
                            value_15 = _roots.keep(value_14)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_17 = _Cell(True)
                                _roots.operands[-1].append(value_17)
                                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell(False)
                                _roots.operands[-1].append(value_20)
                                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _roots.operands[-1].append(value_22)
                                value_23 = local_t2p_l13169_a9264f8760_0.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l13170_29617818ba_1.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_25, value_28)
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = _roots.keep(_Vector([value_19, value_22, value_30], 3))
                                local_t2p_l13172_af7f4b564e_31 = _roots.bind(_Cell(value_31))
                            value_33 = _roots.keep(local_t2p_l13172_af7f4b564e_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_16, value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _roots.keep(_Vector([value_5, value_8, value_37], 3))
                        local_t2p_l13173_ae890e797b_38 = _roots.bind(_Cell(value_38))
                    value_40 = _roots.keep(local_t2p_l13173_ae890e797b_38)
                    value_41 = _roots.keep(value_40)
                _roots.operands[0].append(value_41)
                return value_41
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e(state, local_t2p_l13299_a31a5a8752_0, local_t2p_l13300_6440c245e9_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e, unit_232313f05355, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e = True
    with state._heap.frame(state, (local_t2p_l13299_a31a5a8752_0, local_t2p_l13300_6440c245e9_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13300_6440c245e9_1.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13299_a31a5a8752_0.get()
                        _roots.operands[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b(state, value_5, value_10)
                        if value_11:
                            value_13 = local_t2p_l13300_6440c245e9_1.get()
                            _roots.operands[-1].append(value_13)
                            value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                            _roots.operands[-1].append(value_14)
                            value_12 = value_14
                        else:
                            value_15 = local_t2p_l13299_a31a5a8752_0.get()
                            _roots.operands[-1].append(value_15)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                            _roots.operands[-1].append(value_17)
                            value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            with _roots.heap.scope_context:
                                try:
                                    value_20 = local_t2p_l13300_6440c245e9_1.get()
                                    value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                    value_22 = _Cell(value_21)
                                    value_23 = _Vector([value_22], 1)
                                    local_t2p_l13301_550422856c_23 = _roots.bind(_Cell(value_23))
                                finally:
                                    _roots.heap.poll()
                                value_25 = _roots.keep(local_t2p_l13301_550422856c_23)
                                value_26 = _roots.keep(value_25)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_19, value_27)
                            _roots.operands[-1].append(value_28)
                            value_12 = value_28
                        value_29 = _Cell(value_12)
                        _roots.operands[-1].append(value_29)
                        value_30 = _roots.keep(_Vector([value_29], 1))
                        local_t2p_l13302_655e5c39f8_30 = _roots.bind(_Cell(value_30))
                    value_32 = _roots.keep(local_t2p_l13302_655e5c39f8_30)
                    value_33 = _roots.keep(value_32)
                _roots.operands[0].append(value_33)
                return value_33
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2(state, local_t2p_l13404_216bf54114_0, local_t2p_l13405_f8ff50ae0f_1, local_t2p_l13406_3830875282_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2, unit_628c875e6a60, unit_8bbb157562b1, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2 = True
    with state._heap.frame(state, (local_t2p_l13404_216bf54114_0, local_t2p_l13405_f8ff50ae0f_1, local_t2p_l13406_3830875282_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13405_f8ff50ae0f_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("closePopupAt")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l13404_216bf54114_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13406_3830875282_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12(capture0, capture1):
                    def invoke():
                        return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79(state, capture0, capture1)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        value_15 = capture1.get()
                        value_16 = _Cell(value_15)
                        return value_12(value_14, value_16)
                    return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79), (state, capture0, capture1,))
                value_17 = _roots.keep(value_12(value_9, value_11))
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_6, value_7, value_18)
                _roots.operands[-1].append(value_19)
            with _roots.heap.statement_context:
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
