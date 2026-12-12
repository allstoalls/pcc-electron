# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506 = False
def fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506(state, local_t2p_l12984_6720c9ed0e_0, local_t2p_l12985_df7afca2b0_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506"
    global _linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506, unit_6d494b0c8e2e, unit_8bbb157562b1, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506 = True
    with state._heap.frame(state, (local_t2p_l12984_6720c9ed0e_0, local_t2p_l12985_df7afca2b0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12984_6720c9ed0e_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l12985_df7afca2b0_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_7)
                if value_8:
                    value_10 = local_t2p_l12984_6720c9ed0e_0.get()
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = (value_11._fields[10].get() if value_11._addressed & (1 << 10) else value_11._fields[10])
                    _roots.operands[-1].append(value_12)
                    value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _roots.operands[-1].append(value_14)
                    value_15 = local_t2p_l12985_df7afca2b0_1.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_14, value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell("checked")
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_19, value_20)
                    _roots.operands[-1].append(value_21)
                    value_9 = value_21
                else:
                    value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_22)
                    value_9 = value_22
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb = False
def fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb(state, local_t2p_l13038_3514283002_0, local_t2p_l13039_81f5de0b47_1, local_t2p_l13040_7d029fa308_2, local_t2p_l13041_4f867d14ef_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb"
    global _linked_fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb, unit_0b1c3bff8510, unit_232313f05355, unit_35b2ab2ca7b5, unit_42844f8c6129, unit_48c1dcfe8c6f, unit_4d89f1d7a209, unit_51fda80c043a, unit_5a475095fe6b, unit_628c875e6a60, unit_63d147cc25ef, unit_6d494b0c8e2e, unit_73e301235121, unit_76da72ea933b, unit_7b3fe7ddb961, unit_7d7329cf44ae, unit_8bbb157562b1, unit_94fcf8ebe408, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b1f6539e7382, unit_c2a8bed8a9b9, unit_c5fed1039dd5, unit_c88a2e835aed, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_9 as unit_35b2ab2ca7b5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_0 as unit_63d147cc25ef
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb = True
    with state._heap.frame(state, (local_t2p_l13038_3514283002_0, local_t2p_l13039_81f5de0b47_1, local_t2p_l13040_7d029fa308_2, local_t2p_l13041_4f867d14ef_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13041_4f867d14ef_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_7)
                if value_8:
                    value_10 = local_t2p_l13041_4f867d14ef_3.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                    _roots.operands[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _roots.operands[-1].append(value_12)
                    value_13 = _Cell("constructor")
                    _roots.operands[-1].append(value_13)
                    value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                    _roots.operands[-1].append(value_14)
                    value_9 = value_14
                else:
                    value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_15)
                    value_9 = value_15
                value_16 = _Cell(value_9)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l13038_3514283002_0.get()
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_16, value_21)
                value_23 = _roots.keep(not (value_22))
                if value_23:
                    with _roots.heap.statement_context:
                        value_24 = _Cell("Invalid item")
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_24)
                        _roots.operands[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l13040_7d029fa308_2.get()
                _roots.operands[-1].append(value_26)
                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(0.0)
                _roots.operands[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell("Lt")
                _roots.operands[-1].append(value_32)
                value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_28, value_31, value_32)
                if value_33:
                    with _roots.heap.statement_context:
                        value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = local_t2p_l13040_7d029fa308_2.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_38)
                        value_40 = "Position " + value_39
                        value_41 = value_40 + " cannot be less than 0"
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_35, value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_44)
                        _roots.operands[-1].append(value_45)
                        _roots.operands[0].append(value_45)
                        return value_45
                else:
                    pass
            with _roots.heap.statement_context:
                value_46 = local_t2p_l13039_81f5de0b47_1.get()
                _roots.operands[-1].append(value_46)
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell("getItemCount")
                _roots.operands[-1].append(value_49)
                def value_50():
                    def invoke():
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846(state)
                    def clone():
                        return value_50()
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_48, value_49, value_52)
                _roots.operands[-1].append(value_53)
                local_t2p_l13042_d1e4b2084e_53 = _roots.bind(_Cell(value_53))
            with _roots.heap.statement_context:
                value_55 = local_t2p_l13040_7d029fa308_2.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l13042_d1e4b2084e_53.get()
                _roots.operands[-1].append(value_58)
                value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell("Gt")
                _roots.operands[-1].append(value_61)
                value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_57, value_60, value_61)
                if value_62:
                    with _roots.heap.statement_context:
                        value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l13040_7d029fa308_2.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_67)
                        value_69 = "Position " + value_68
                        value_70 = value_69 + " cannot be greater than the total MenuItem count"
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_64, value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_73)
                        _roots.operands[-1].append(value_74)
                        _roots.operands[0].append(value_74)
                        return value_74
                else:
                    pass
            with _roots.heap.statement_context:
                value_75 = local_t2p_l13041_4f867d14ef_3.get()
                _roots.operands[-1].append(value_75)
                value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell("type")
                _roots.operands[-1].append(value_78)
                value_79 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_77, value_78)
                _roots.operands[-1].append(value_79)
                local_t2p_l13043_def7b44a5c_79 = _roots.bind(_Cell(value_79))
            with _roots.heap.statement_context:
                value_81 = local_t2p_l13043_def7b44a5c_79.get()
                _roots.operands[-1].append(value_81)
                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = _Cell("separator")
                _roots.operands[-1].append(value_84)
                value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_84)
                _roots.operands[-1].append(value_85)
                value_86 = _Cell(value_85)
                _roots.operands[-1].append(value_86)
                value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_83, value_86)
                if value_87:
                    with _roots.heap.statement_context:
                        value_88 = local_t2p_l13039_81f5de0b47_1.get()
                        _roots.operands[-1].append(value_88)
                        value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = _Cell("insertSeparator")
                        _roots.operands[-1].append(value_91)
                        value_92 = local_t2p_l13040_7d029fa308_2.get()
                        _roots.operands[-1].append(value_92)
                        value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                        _roots.operands[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _roots.operands[-1].append(value_94)
                        def value_95(capture0):
                            def invoke():
                                return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11(state, capture0)
                            def clone():
                                value_96 = capture0.get()
                                value_97 = _storage._copy_37f69ecb266d05(value_96, True)
                                value_98 = _Cell(value_97)
                                return value_95(value_98)
                            return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11), (state, capture0,))
                        value_99 = _roots.keep(value_95(value_94))
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        value_101 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_90, value_91, value_100)
                        _roots.operands[-1].append(value_101)
                else:
                    with _roots.heap.statement_context:
                        value_102 = local_t2p_l13043_def7b44a5c_79.get()
                        _roots.operands[-1].append(value_102)
                        value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                        _roots.operands[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _roots.operands[-1].append(value_104)
                        value_105 = _Cell("radio")
                        _roots.operands[-1].append(value_105)
                        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_105)
                        _roots.operands[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _roots.operands[-1].append(value_107)
                        value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_104, value_107)
                        if value_108:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_109 = local_t2p_l13041_4f867d14ef_3.get()
                                    _roots.operands[-1].append(value_109)
                                    value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                                    _roots.operands[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _roots.operands[-1].append(value_111)
                                    value_112 = _Cell("overrideReadOnlyProperty")
                                    _roots.operands[-1].append(value_112)
                                    value_113 = local_t2p_l13038_3514283002_0.get()
                                    _roots.operands[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _roots.operands[-1].append(value_114)
                                    value_115 = local_t2p_l13039_81f5de0b47_1.get()
                                    _roots.operands[-1].append(value_115)
                                    value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                                    _roots.operands[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _roots.operands[-1].append(value_117)
                                    value_118 = local_t2p_l13040_7d029fa308_2.get()
                                    _roots.operands[-1].append(value_118)
                                    value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                                    _roots.operands[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _roots.operands[-1].append(value_120)
                                    def value_121(capture0, capture1, capture2):
                                        def invoke():
                                            return fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24(state, capture0, capture1, capture2)
                                        def clone():
                                            value_122 = capture0.get()
                                            value_123 = _Cell(value_122)
                                            value_124 = capture1.get()
                                            value_125 = _storage._copy_37f69ecb266d05(value_124, True)
                                            value_126 = _Cell(value_125)
                                            value_127 = capture2.get()
                                            value_128 = _storage._copy_37f69ecb266d05(value_127, True)
                                            value_129 = _Cell(value_128)
                                            return value_121(value_123, value_126, value_129)
                                        return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24), (state, capture0, capture1, capture2,))
                                    value_130 = _roots.keep(value_121(value_114, value_117, value_120))
                                    value_131 = _Cell(value_130)
                                    _roots.operands[-1].append(value_131)
                                    value_132 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_111, value_112, value_131)
                                    _roots.operands[-1].append(value_132)
                                with _roots.heap.statement_context:
                                    value_133 = local_t2p_l13039_81f5de0b47_1.get()
                                    _roots.operands[-1].append(value_133)
                                    value_134 = _storage._copy_37f69ecb266d05(value_133, False)
                                    _roots.operands[-1].append(value_134)
                                    value_135 = _Cell(value_134)
                                    _roots.operands[-1].append(value_135)
                                    value_136 = _Cell("groupsMap")
                                    _roots.operands[-1].append(value_136)
                                    value_137 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_135, value_136)
                                    _roots.operands[-1].append(value_137)
                                    local_t2p_l13044_2519b5ce64_137 = _roots.bind(_Cell(value_137))
                                with _roots.heap.statement_context:
                                    value_139 = local_t2p_l13041_4f867d14ef_3.get()
                                    _roots.operands[-1].append(value_139)
                                    value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                                    _roots.operands[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _roots.operands[-1].append(value_141)
                                    value_142 = _Cell("groupId")
                                    _roots.operands[-1].append(value_142)
                                    value_143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_141, value_142)
                                    _roots.operands[-1].append(value_143)
                                    local_t2p_l13045_a69d8e4068_143 = _roots.bind(_Cell(value_143))
                                with _roots.heap.statement_context:
                                    value_145 = local_t2p_l13044_2519b5ce64_137.get()
                                    _roots.operands[-1].append(value_145)
                                    value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                                    _roots.operands[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _roots.operands[-1].append(value_147)
                                    value_148 = local_t2p_l13045_a69d8e4068_143.get()
                                    _roots.operands[-1].append(value_148)
                                    value_149 = _storage._copy_37f69ecb266d05(value_148, False)
                                    _roots.operands[-1].append(value_149)
                                    value_150 = _Cell(value_149)
                                    _roots.operands[-1].append(value_150)
                                    value_151 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_147, value_150)
                                    _roots.operands[-1].append(value_151)
                                    value_152 = _Cell(value_151)
                                    _roots.operands[-1].append(value_152)
                                    value_153 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_152)
                                    if value_153:
                                        def value_154():
                                            with _roots.heap.statement_context:
                                                value_155 = local_t2p_l13044_2519b5ce64_137.get()
                                                _roots.operands[-1].append(value_155)
                                                value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                                                _roots.operands[-1].append(value_156)
                                                value_157 = _Cell(value_156)
                                                _roots.operands[-1].append(value_157)
                                                value_158 = local_t2p_l13045_a69d8e4068_143.get()
                                                _roots.operands[-1].append(value_158)
                                                value_159 = _storage._copy_37f69ecb266d05(value_158, False)
                                                _roots.operands[-1].append(value_159)
                                                value_160 = _Cell(value_159)
                                                _roots.operands[-1].append(value_160)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_161 = _Vector([], 0)
                                                        local_t2p_l13046_f26920d1ae_161 = _roots.bind(_Cell(value_161))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_163 = _roots.keep(local_t2p_l13046_f26920d1ae_161)
                                                    value_164 = _roots.keep(value_163)
                                                value_165 = _Cell(value_164)
                                                _roots.operands[-1].append(value_165)
                                                value_166 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_165)
                                                _roots.operands[-1].append(value_166)
                                                value_167 = _Cell(value_166)
                                                _roots.operands[-1].append(value_167)
                                                value_168 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_157, value_160, value_167)
                                        value_154()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_169 = local_t2p_l13039_81f5de0b47_1.get()
                                    _roots.operands[-1].append(value_169)
                                    value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                                    _roots.operands[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _roots.operands[-1].append(value_171)
                                    value_172 = _Cell("groupsMap")
                                    _roots.operands[-1].append(value_172)
                                    value_173 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_171, value_172)
                                    _roots.operands[-1].append(value_173)
                                    value_174 = _Cell(value_173)
                                    _roots.operands[-1].append(value_174)
                                    value_175 = local_t2p_l13041_4f867d14ef_3.get()
                                    _roots.operands[-1].append(value_175)
                                    value_176 = _storage._copy_37f69ecb266d05(value_175, False)
                                    _roots.operands[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _roots.operands[-1].append(value_177)
                                    value_178 = _Cell("groupId")
                                    _roots.operands[-1].append(value_178)
                                    value_179 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_177, value_178)
                                    _roots.operands[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _roots.operands[-1].append(value_180)
                                    value_181 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_174, value_180)
                                    _roots.operands[-1].append(value_181)
                                    value_182 = _Cell(value_181)
                                    _roots.operands[-1].append(value_182)
                                    value_183 = _Cell("push")
                                    _roots.operands[-1].append(value_183)
                                    value_184 = local_t2p_l13041_4f867d14ef_3.get()
                                    _roots.operands[-1].append(value_184)
                                    value_185 = _storage._copy_37f69ecb266d05(value_184, False)
                                    _roots.operands[-1].append(value_185)
                                    value_186 = _Cell(value_185)
                                    _roots.operands[-1].append(value_186)
                                    def value_187(capture0):
                                        def invoke():
                                            return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7(state, capture0)
                                        def clone():
                                            value_188 = capture0.get()
                                            value_189 = _storage._copy_37f69ecb266d05(value_188, True)
                                            value_190 = _Cell(value_189)
                                            return value_187(value_190)
                                        return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7), (state, capture0,))
                                    value_191 = _roots.keep(value_187(value_186))
                                    value_192 = _Cell(value_191)
                                    _roots.operands[-1].append(value_192)
                                    value_193 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_182, value_183, value_192)
                                    _roots.operands[-1].append(value_193)
                                with _roots.heap.statement_context:
                                    value_194 = local_t2p_l13038_3514283002_0.get()
                                    _roots.operands[-1].append(value_194)
                                    if value_194 is None:
                                        raise PortableFault(1, None)
                                    value_195 = value_194.get()
                                    _roots.operands[-1].append(value_195)
                                    value_196 = (value_195._fields[8].get() if value_195._addressed & (1 << 8) else value_195._fields[8])
                                    _roots.operands[-1].append(value_196)
                                    value_197 = _storage._copy_37f69ecb266d05(value_196, False)
                                    _roots.operands[-1].append(value_197)
                                    value_198 = _Cell(value_197)
                                    _roots.operands[-1].append(value_198)
                                    value_199 = _Cell("set")
                                    _roots.operands[-1].append(value_199)
                                    value_200 = local_t2p_l13041_4f867d14ef_3.get()
                                    _roots.operands[-1].append(value_200)
                                    value_201 = _storage._copy_37f69ecb266d05(value_200, False)
                                    _roots.operands[-1].append(value_201)
                                    value_202 = _Cell(value_201)
                                    _roots.operands[-1].append(value_202)
                                    def value_203(capture0):
                                        def invoke():
                                            return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be(state, capture0)
                                        def clone():
                                            value_204 = capture0.get()
                                            value_205 = _storage._copy_37f69ecb266d05(value_204, True)
                                            value_206 = _Cell(value_205)
                                            return value_203(value_206)
                                        return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be), (state, capture0,))
                                    value_207 = _roots.keep(value_203(value_202))
                                    value_208 = _Cell(value_207)
                                    _roots.operands[-1].append(value_208)
                                    value_209 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_198, value_199, value_208)
                                    _roots.operands[-1].append(value_209)
                                with _roots.heap.statement_context:
                                    value_210 = local_t2p_l13041_4f867d14ef_3.get()
                                    _roots.operands[-1].append(value_210)
                                    value_211 = _storage._copy_37f69ecb266d05(value_210, False)
                                    _roots.operands[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _roots.operands[-1].append(value_212)
                                    value_213 = _Cell("checked")
                                    _roots.operands[-1].append(value_213)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_214 = _Cell("enumerable")
                                            value_215 = _Cell("get")
                                            value_216 = _Cell("set")
                                            value_217 = _Vector([value_214, value_215, value_216], 3)
                                            local_t2p_l13047_5a925afaa9_217 = _roots.bind(_Cell(value_217))
                                        finally:
                                            _roots.heap.poll()
                                        value_219 = _roots.keep(local_t2p_l13047_5a925afaa9_217)
                                        value_220 = _roots.keep(value_219)
                                    value_221 = _Cell(value_220)
                                    _roots.operands[-1].append(value_221)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_222 = _Cell(True)
                                            _roots.operands[-1].append(value_222)
                                            value_223 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_222)
                                            _roots.operands[-1].append(value_223)
                                            value_224 = _Cell(value_223)
                                            _roots.operands[-1].append(value_224)
                                            value_225 = _Cell("get")
                                            _roots.operands[-1].append(value_225)
                                            value_226 = _Cell(0.0)
                                            _roots.operands[-1].append(value_226)
                                            value_227 = _Cell("()=>c.get(e)")
                                            _roots.operands[-1].append(value_227)
                                            value_228 = local_t2p_l13038_3514283002_0.get()
                                            _roots.operands[-1].append(value_228)
                                            value_229 = _Cell(value_228)
                                            _roots.operands[-1].append(value_229)
                                            value_230 = local_t2p_l13041_4f867d14ef_3.get()
                                            _roots.operands[-1].append(value_230)
                                            value_231 = _storage._copy_37f69ecb266d05(value_230, False)
                                            _roots.operands[-1].append(value_231)
                                            value_232 = _Cell(value_231)
                                            _roots.operands[-1].append(value_232)
                                            def value_233(capture0, capture1):
                                                def invoke(argument2, argument3):
                                                    return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    value_234 = capture0.get()
                                                    value_235 = _Cell(value_234)
                                                    value_236 = capture1.get()
                                                    value_237 = _storage._copy_37f69ecb266d05(value_236, True)
                                                    value_238 = _Cell(value_237)
                                                    return value_233(value_235, value_238)
                                                return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76), (state, capture0, capture1,))
                                            value_239 = _roots.keep(value_233(value_229, value_232))
                                            value_240 = _Cell(value_239)
                                            _roots.operands[-1].append(value_240)
                                            value_241 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_225, value_226, value_227, value_240)
                                            _roots.operands[-1].append(value_241)
                                            value_242 = _Cell(value_241)
                                            _roots.operands[-1].append(value_242)
                                            value_243 = _Cell("set")
                                            _roots.operands[-1].append(value_243)
                                            value_244 = _Cell(0.0)
                                            _roots.operands[-1].append(value_244)
                                            value_245 = _Cell("()=>{for(const t of this.groupsMap[e.groupId])t!==e&&c.set(t,!1);c.set(e,!0)}")
                                            _roots.operands[-1].append(value_245)
                                            value_246 = local_t2p_l13038_3514283002_0.get()
                                            _roots.operands[-1].append(value_246)
                                            value_247 = _Cell(value_246)
                                            _roots.operands[-1].append(value_247)
                                            value_248 = local_t2p_l13039_81f5de0b47_1.get()
                                            _roots.operands[-1].append(value_248)
                                            value_249 = _storage._copy_37f69ecb266d05(value_248, False)
                                            _roots.operands[-1].append(value_249)
                                            value_250 = _Cell(value_249)
                                            _roots.operands[-1].append(value_250)
                                            value_251 = local_t2p_l13041_4f867d14ef_3.get()
                                            _roots.operands[-1].append(value_251)
                                            value_252 = _storage._copy_37f69ecb266d05(value_251, False)
                                            _roots.operands[-1].append(value_252)
                                            value_253 = _Cell(value_252)
                                            _roots.operands[-1].append(value_253)
                                            def value_254(capture0, capture1, capture2):
                                                def invoke(argument3, argument4):
                                                    return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_255 = capture0.get()
                                                    value_256 = _Cell(value_255)
                                                    value_257 = capture1.get()
                                                    value_258 = _storage._copy_37f69ecb266d05(value_257, True)
                                                    value_259 = _Cell(value_258)
                                                    value_260 = capture2.get()
                                                    value_261 = _storage._copy_37f69ecb266d05(value_260, True)
                                                    value_262 = _Cell(value_261)
                                                    return value_254(value_256, value_259, value_262)
                                                return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a), (state, capture0, capture1, capture2,))
                                            value_263 = _roots.keep(value_254(value_247, value_250, value_253))
                                            value_264 = _Cell(value_263)
                                            _roots.operands[-1].append(value_264)
                                            value_265 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_243, value_244, value_245, value_264)
                                            _roots.operands[-1].append(value_265)
                                            value_266 = _Cell(value_265)
                                            _roots.operands[-1].append(value_266)
                                            value_267 = _roots.keep(_Vector([value_224, value_242, value_266], 3))
                                            local_t2p_l13048_4437c96e6e_267 = _roots.bind(_Cell(value_267))
                                        value_269 = _roots.keep(local_t2p_l13048_4437c96e6e_267)
                                        value_270 = _roots.keep(value_269)
                                    value_271 = _Cell(value_270)
                                    _roots.operands[-1].append(value_271)
                                    value_272 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_221, value_271)
                                    _roots.operands[-1].append(value_272)
                                    value_273 = _Cell(value_272)
                                    _roots.operands[-1].append(value_273)
                                    value_274 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_212, value_213, value_273)
                                with _roots.heap.statement_context:
                                    value_275 = local_t2p_l13039_81f5de0b47_1.get()
                                    _roots.operands[-1].append(value_275)
                                    value_276 = _storage._copy_37f69ecb266d05(value_275, False)
                                    _roots.operands[-1].append(value_276)
                                    value_277 = _Cell(value_276)
                                    _roots.operands[-1].append(value_277)
                                    value_278 = _Cell("insertRadioItem")
                                    _roots.operands[-1].append(value_278)
                                    value_279 = local_t2p_l13040_7d029fa308_2.get()
                                    _roots.operands[-1].append(value_279)
                                    value_280 = _storage._copy_37f69ecb266d05(value_279, False)
                                    _roots.operands[-1].append(value_280)
                                    value_281 = _Cell(value_280)
                                    _roots.operands[-1].append(value_281)
                                    value_282 = local_t2p_l13041_4f867d14ef_3.get()
                                    _roots.operands[-1].append(value_282)
                                    value_283 = _storage._copy_37f69ecb266d05(value_282, False)
                                    _roots.operands[-1].append(value_283)
                                    value_284 = _Cell(value_283)
                                    _roots.operands[-1].append(value_284)
                                    def value_285(capture0, capture1):
                                        def invoke():
                                            return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded(state, capture0, capture1)
                                        def clone():
                                            value_286 = capture0.get()
                                            value_287 = _storage._copy_37f69ecb266d05(value_286, True)
                                            value_288 = _Cell(value_287)
                                            value_289 = capture1.get()
                                            value_290 = _storage._copy_37f69ecb266d05(value_289, True)
                                            value_291 = _Cell(value_290)
                                            return value_285(value_288, value_291)
                                        return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded), (state, capture0, capture1,))
                                    value_292 = _roots.keep(value_285(value_281, value_284))
                                    value_293 = _Cell(value_292)
                                    _roots.operands[-1].append(value_293)
                                    value_294 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_277, value_278, value_293)
                                    _roots.operands[-1].append(value_294)
                        else:
                            with _roots.heap.statement_context:
                                value_295 = local_t2p_l13043_def7b44a5c_79.get()
                                _roots.operands[-1].append(value_295)
                                value_296 = _storage._copy_37f69ecb266d05(value_295, False)
                                _roots.operands[-1].append(value_296)
                                value_297 = _Cell(value_296)
                                _roots.operands[-1].append(value_297)
                                value_298 = _Cell("submenu")
                                _roots.operands[-1].append(value_298)
                                value_299 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_298)
                                _roots.operands[-1].append(value_299)
                                value_300 = _Cell(value_299)
                                _roots.operands[-1].append(value_300)
                                value_301 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_297, value_300)
                                value_302 = value_301
                                if not value_301:
                                    value_303 = local_t2p_l13043_def7b44a5c_79.get()
                                    _roots.operands[-1].append(value_303)
                                    value_304 = _storage._copy_37f69ecb266d05(value_303, False)
                                    _roots.operands[-1].append(value_304)
                                    value_305 = _Cell(value_304)
                                    _roots.operands[-1].append(value_305)
                                    value_306 = _Cell("palette")
                                    _roots.operands[-1].append(value_306)
                                    value_307 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_306)
                                    _roots.operands[-1].append(value_307)
                                    value_308 = _Cell(value_307)
                                    _roots.operands[-1].append(value_308)
                                    value_309 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_305, value_308)
                                    value_302 = value_309
                                if value_302:
                                    with _roots.heap.statement_context:
                                        value_310 = local_t2p_l13039_81f5de0b47_1.get()
                                        _roots.operands[-1].append(value_310)
                                        value_311 = _storage._copy_37f69ecb266d05(value_310, False)
                                        _roots.operands[-1].append(value_311)
                                        value_312 = _Cell(value_311)
                                        _roots.operands[-1].append(value_312)
                                        value_313 = _Cell("insertSubMenu")
                                        _roots.operands[-1].append(value_313)
                                        value_314 = local_t2p_l13040_7d029fa308_2.get()
                                        _roots.operands[-1].append(value_314)
                                        value_315 = _storage._copy_37f69ecb266d05(value_314, False)
                                        _roots.operands[-1].append(value_315)
                                        value_316 = _Cell(value_315)
                                        _roots.operands[-1].append(value_316)
                                        value_317 = local_t2p_l13041_4f867d14ef_3.get()
                                        _roots.operands[-1].append(value_317)
                                        value_318 = _storage._copy_37f69ecb266d05(value_317, False)
                                        _roots.operands[-1].append(value_318)
                                        value_319 = _Cell(value_318)
                                        _roots.operands[-1].append(value_319)
                                        def value_320(capture0, capture1):
                                            def invoke():
                                                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4(state, capture0, capture1)
                                            def clone():
                                                value_321 = capture0.get()
                                                value_322 = _storage._copy_37f69ecb266d05(value_321, True)
                                                value_323 = _Cell(value_322)
                                                value_324 = capture1.get()
                                                value_325 = _storage._copy_37f69ecb266d05(value_324, True)
                                                value_326 = _Cell(value_325)
                                                return value_320(value_323, value_326)
                                            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4), (state, capture0, capture1,))
                                        value_327 = _roots.keep(value_320(value_316, value_319))
                                        value_328 = _Cell(value_327)
                                        _roots.operands[-1].append(value_328)
                                        value_329 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_312, value_313, value_328)
                                        _roots.operands[-1].append(value_329)
                                else:
                                    with _roots.heap.statement_context:
                                        value_330 = local_t2p_l13043_def7b44a5c_79.get()
                                        _roots.operands[-1].append(value_330)
                                        value_331 = _storage._copy_37f69ecb266d05(value_330, False)
                                        _roots.operands[-1].append(value_331)
                                        value_332 = _Cell(value_331)
                                        _roots.operands[-1].append(value_332)
                                        value_333 = _Cell("checkbox")
                                        _roots.operands[-1].append(value_333)
                                        value_334 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_333)
                                        _roots.operands[-1].append(value_334)
                                        value_335 = _Cell(value_334)
                                        _roots.operands[-1].append(value_335)
                                        value_336 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_332, value_335)
                                        if value_336:
                                            def value_337():
                                                with _roots.heap.statement_context:
                                                    value_338 = local_t2p_l13039_81f5de0b47_1.get()
                                                    _roots.operands[-1].append(value_338)
                                                    value_339 = _storage._copy_37f69ecb266d05(value_338, False)
                                                    _roots.operands[-1].append(value_339)
                                                    value_340 = _Cell(value_339)
                                                    _roots.operands[-1].append(value_340)
                                                    value_341 = _Cell("insertCheckItem")
                                                    _roots.operands[-1].append(value_341)
                                                    value_342 = local_t2p_l13040_7d029fa308_2.get()
                                                    _roots.operands[-1].append(value_342)
                                                    value_343 = _storage._copy_37f69ecb266d05(value_342, False)
                                                    _roots.operands[-1].append(value_343)
                                                    value_344 = _Cell(value_343)
                                                    _roots.operands[-1].append(value_344)
                                                    value_345 = local_t2p_l13041_4f867d14ef_3.get()
                                                    _roots.operands[-1].append(value_345)
                                                    value_346 = _storage._copy_37f69ecb266d05(value_345, False)
                                                    _roots.operands[-1].append(value_346)
                                                    value_347 = _Cell(value_346)
                                                    _roots.operands[-1].append(value_347)
                                                    def value_348(capture0, capture1):
                                                        def invoke():
                                                            return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256(state, capture0, capture1)
                                                        def clone():
                                                            value_349 = capture0.get()
                                                            value_350 = _storage._copy_37f69ecb266d05(value_349, True)
                                                            value_351 = _Cell(value_350)
                                                            value_352 = capture1.get()
                                                            value_353 = _storage._copy_37f69ecb266d05(value_352, True)
                                                            value_354 = _Cell(value_353)
                                                            return value_348(value_351, value_354)
                                                        return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256), (state, capture0, capture1,))
                                                    value_355 = _roots.keep(value_348(value_344, value_347))
                                                    value_356 = _Cell(value_355)
                                                    _roots.operands[-1].append(value_356)
                                                    value_357 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_340, value_341, value_356)
                                                    _roots.operands[-1].append(value_357)
                                            value_337()
                                        else:
                                            def value_358():
                                                with _roots.heap.statement_context:
                                                    value_359 = local_t2p_l13043_def7b44a5c_79.get()
                                                    _roots.operands[-1].append(value_359)
                                                    value_360 = _storage._copy_37f69ecb266d05(value_359, False)
                                                    _roots.operands[-1].append(value_360)
                                                    value_361 = _Cell(value_360)
                                                    _roots.operands[-1].append(value_361)
                                                    value_362 = _Cell("normal")
                                                    _roots.operands[-1].append(value_362)
                                                    value_363 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_362)
                                                    _roots.operands[-1].append(value_363)
                                                    value_364 = _Cell(value_363)
                                                    _roots.operands[-1].append(value_364)
                                                    value_365 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_361, value_364)
                                                    value_366 = value_365
                                                    if not value_365:
                                                        value_367 = local_t2p_l13043_def7b44a5c_79.get()
                                                        _roots.operands[-1].append(value_367)
                                                        value_368 = _storage._copy_37f69ecb266d05(value_367, False)
                                                        _roots.operands[-1].append(value_368)
                                                        value_369 = _Cell(value_368)
                                                        _roots.operands[-1].append(value_369)
                                                        value_370 = _Cell("header")
                                                        _roots.operands[-1].append(value_370)
                                                        value_371 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_370)
                                                        _roots.operands[-1].append(value_371)
                                                        value_372 = _Cell(value_371)
                                                        _roots.operands[-1].append(value_372)
                                                        value_373 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_369, value_372)
                                                        value_366 = value_373
                                                    if value_366:
                                                        with _roots.heap.statement_context:
                                                            value_374 = local_t2p_l13039_81f5de0b47_1.get()
                                                            _roots.operands[-1].append(value_374)
                                                            value_375 = _storage._copy_37f69ecb266d05(value_374, False)
                                                            _roots.operands[-1].append(value_375)
                                                            value_376 = _Cell(value_375)
                                                            _roots.operands[-1].append(value_376)
                                                            value_377 = _Cell("insertItem")
                                                            _roots.operands[-1].append(value_377)
                                                            value_378 = local_t2p_l13040_7d029fa308_2.get()
                                                            _roots.operands[-1].append(value_378)
                                                            value_379 = _storage._copy_37f69ecb266d05(value_378, False)
                                                            _roots.operands[-1].append(value_379)
                                                            value_380 = _Cell(value_379)
                                                            _roots.operands[-1].append(value_380)
                                                            value_381 = local_t2p_l13041_4f867d14ef_3.get()
                                                            _roots.operands[-1].append(value_381)
                                                            value_382 = _storage._copy_37f69ecb266d05(value_381, False)
                                                            _roots.operands[-1].append(value_382)
                                                            value_383 = _Cell(value_382)
                                                            _roots.operands[-1].append(value_383)
                                                            def value_384(capture0, capture1):
                                                                def invoke():
                                                                    return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d(state, capture0, capture1)
                                                                def clone():
                                                                    value_385 = capture0.get()
                                                                    value_386 = _storage._copy_37f69ecb266d05(value_385, True)
                                                                    value_387 = _Cell(value_386)
                                                                    value_388 = capture1.get()
                                                                    value_389 = _storage._copy_37f69ecb266d05(value_388, True)
                                                                    value_390 = _Cell(value_389)
                                                                    return value_384(value_387, value_390)
                                                                return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d), (state, capture0, capture1,))
                                                            value_391 = _roots.keep(value_384(value_380, value_383))
                                                            value_392 = _Cell(value_391)
                                                            _roots.operands[-1].append(value_392)
                                                            value_393 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_376, value_377, value_392)
                                                            _roots.operands[-1].append(value_393)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_394 = _Cell("t2p: Electron Menu insert requires an admitted item type")
                                                            _roots.operands[-1].append(value_394)
                                                            value_395 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_394)
                                                            _roots.operands[-1].append(value_395)
                                                            raise _Return(value_395)
                                            value_358()
            with _roots.heap.statement_context:
                value_396 = local_t2p_l13041_4f867d14ef_3.get()
                _roots.operands[-1].append(value_396)
                value_397 = _storage._copy_37f69ecb266d05(value_396, False)
                _roots.operands[-1].append(value_397)
                value_398 = _Cell(value_397)
                _roots.operands[-1].append(value_398)
                value_399 = _Cell("overrideReadOnlyProperty")
                _roots.operands[-1].append(value_399)
                value_400 = local_t2p_l13039_81f5de0b47_1.get()
                _roots.operands[-1].append(value_400)
                value_401 = _storage._copy_37f69ecb266d05(value_400, False)
                _roots.operands[-1].append(value_401)
                value_402 = _Cell(value_401)
                _roots.operands[-1].append(value_402)
                def value_403(capture0):
                    def invoke():
                        return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955(state, capture0)
                    def clone():
                        value_404 = capture0.get()
                        value_405 = _storage._copy_37f69ecb266d05(value_404, True)
                        value_406 = _Cell(value_405)
                        return value_403(value_406)
                    return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955), (state, capture0,))
                value_407 = _roots.keep(value_403(value_402))
                value_408 = _Cell(value_407)
                _roots.operands[-1].append(value_408)
                value_409 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_398, value_399, value_408)
                _roots.operands[-1].append(value_409)
            with _roots.heap.statement_context:
                value_410 = local_t2p_l13039_81f5de0b47_1.get()
                _roots.operands[-1].append(value_410)
                value_411 = _storage._copy_37f69ecb266d05(value_410, False)
                _roots.operands[-1].append(value_411)
                value_412 = _Cell(value_411)
                _roots.operands[-1].append(value_412)
                value_413 = _Cell("items")
                _roots.operands[-1].append(value_413)
                value_414 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_412, value_413)
                _roots.operands[-1].append(value_414)
                value_415 = _Cell(value_414)
                _roots.operands[-1].append(value_415)
                value_416 = _Cell("splice")
                _roots.operands[-1].append(value_416)
                value_417 = local_t2p_l13040_7d029fa308_2.get()
                _roots.operands[-1].append(value_417)
                value_418 = _storage._copy_37f69ecb266d05(value_417, False)
                _roots.operands[-1].append(value_418)
                value_419 = _Cell(value_418)
                _roots.operands[-1].append(value_419)
                value_420 = local_t2p_l13041_4f867d14ef_3.get()
                _roots.operands[-1].append(value_420)
                value_421 = _storage._copy_37f69ecb266d05(value_420, False)
                _roots.operands[-1].append(value_421)
                value_422 = _Cell(value_421)
                _roots.operands[-1].append(value_422)
                def value_423(capture0, capture1):
                    def invoke():
                        return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5(state, capture0, capture1)
                    def clone():
                        value_424 = capture0.get()
                        value_425 = _storage._copy_37f69ecb266d05(value_424, True)
                        value_426 = _Cell(value_425)
                        value_427 = capture1.get()
                        value_428 = _storage._copy_37f69ecb266d05(value_427, True)
                        value_429 = _Cell(value_428)
                        return value_423(value_426, value_429)
                    return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5), (state, capture0, capture1,))
                value_430 = _roots.keep(value_423(value_419, value_422))
                value_431 = _Cell(value_430)
                _roots.operands[-1].append(value_431)
                value_432 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_415, value_416, value_431)
                _roots.operands[-1].append(value_432)
            with _roots.heap.statement_context:
                value_433 = local_t2p_l13039_81f5de0b47_1.get()
                _roots.operands[-1].append(value_433)
                value_434 = _storage._copy_37f69ecb266d05(value_433, False)
                _roots.operands[-1].append(value_434)
                value_435 = _Cell(value_434)
                _roots.operands[-1].append(value_435)
                value_436 = _Cell("commandsMap")
                _roots.operands[-1].append(value_436)
                value_437 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_435, value_436)
                _roots.operands[-1].append(value_437)
                value_438 = _Cell(value_437)
                _roots.operands[-1].append(value_438)
                value_439 = local_t2p_l13041_4f867d14ef_3.get()
                _roots.operands[-1].append(value_439)
                value_440 = _storage._copy_37f69ecb266d05(value_439, False)
                _roots.operands[-1].append(value_440)
                value_441 = _Cell(value_440)
                _roots.operands[-1].append(value_441)
                value_442 = _Cell("commandId")
                _roots.operands[-1].append(value_442)
                value_443 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_441, value_442)
                _roots.operands[-1].append(value_443)
                value_444 = _Cell(value_443)
                _roots.operands[-1].append(value_444)
                value_445 = local_t2p_l13041_4f867d14ef_3.get()
                _roots.operands[-1].append(value_445)
                value_446 = _storage._copy_37f69ecb266d05(value_445, False)
                _roots.operands[-1].append(value_446)
                value_447 = _Cell(value_446)
                _roots.operands[-1].append(value_447)
                value_448 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_438, value_444, value_447)
            with _roots.heap.statement_context:
                value_449 = local_t2p_l13041_4f867d14ef_3.get()
                _roots.operands[-1].append(value_449)
                value_450 = _storage._copy_37f69ecb266d05(value_449, False)
                _roots.operands[-1].append(value_450)
                value_451 = _Cell(value_450)
                _roots.operands[-1].append(value_451)
                value_452 = _Cell("toolTip")
                _roots.operands[-1].append(value_452)
                value_453 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_451, value_452)
                _roots.operands[-1].append(value_453)
                value_454 = _Cell(value_453)
                _roots.operands[-1].append(value_454)
                value_455 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_454)
                if value_455:
                    with _roots.heap.statement_context:
                        value_456 = local_t2p_l13039_81f5de0b47_1.get()
                        _roots.operands[-1].append(value_456)
                        value_457 = _storage._copy_37f69ecb266d05(value_456, False)
                        _roots.operands[-1].append(value_457)
                        value_458 = _Cell(value_457)
                        _roots.operands[-1].append(value_458)
                        value_459 = _Cell("setToolTip")
                        _roots.operands[-1].append(value_459)
                        value_460 = local_t2p_l13040_7d029fa308_2.get()
                        _roots.operands[-1].append(value_460)
                        value_461 = _storage._copy_37f69ecb266d05(value_460, False)
                        _roots.operands[-1].append(value_461)
                        value_462 = _Cell(value_461)
                        _roots.operands[-1].append(value_462)
                        value_463 = local_t2p_l13041_4f867d14ef_3.get()
                        _roots.operands[-1].append(value_463)
                        value_464 = _storage._copy_37f69ecb266d05(value_463, False)
                        _roots.operands[-1].append(value_464)
                        value_465 = _Cell(value_464)
                        _roots.operands[-1].append(value_465)
                        def value_466(capture0, capture1):
                            def invoke():
                                return unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f(state, capture0, capture1)
                            def clone():
                                value_467 = capture0.get()
                                value_468 = _storage._copy_37f69ecb266d05(value_467, True)
                                value_469 = _Cell(value_468)
                                value_470 = capture1.get()
                                value_471 = _storage._copy_37f69ecb266d05(value_470, True)
                                value_472 = _Cell(value_471)
                                return value_466(value_469, value_472)
                            return _Function(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f, invoke, clone, state._function_code(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f), (state, capture0, capture1,))
                        value_473 = _roots.keep(value_466(value_462, value_465))
                        value_474 = _Cell(value_473)
                        _roots.operands[-1].append(value_474)
                        value_475 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_458, value_459, value_474)
                        _roots.operands[-1].append(value_475)
                else:
                    pass
            with _roots.heap.statement_context:
                value_476 = local_t2p_l13041_4f867d14ef_3.get()
                _roots.operands[-1].append(value_476)
                value_477 = _storage._copy_37f69ecb266d05(value_476, False)
                _roots.operands[-1].append(value_477)
                value_478 = _Cell(value_477)
                _roots.operands[-1].append(value_478)
                value_479 = _Cell("icon")
                _roots.operands[-1].append(value_479)
                value_480 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_478, value_479)
                _roots.operands[-1].append(value_480)
                value_481 = _Cell(value_480)
                _roots.operands[-1].append(value_481)
                value_482 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_481)
                if value_482:
                    with _roots.heap.statement_context:
                        value_483 = local_t2p_l13039_81f5de0b47_1.get()
                        _roots.operands[-1].append(value_483)
                        value_484 = _storage._copy_37f69ecb266d05(value_483, False)
                        _roots.operands[-1].append(value_484)
                        value_485 = _Cell(value_484)
                        _roots.operands[-1].append(value_485)
                        value_486 = _Cell("setIcon")
                        _roots.operands[-1].append(value_486)
                        value_487 = local_t2p_l13040_7d029fa308_2.get()
                        _roots.operands[-1].append(value_487)
                        value_488 = _storage._copy_37f69ecb266d05(value_487, False)
                        _roots.operands[-1].append(value_488)
                        value_489 = _Cell(value_488)
                        _roots.operands[-1].append(value_489)
                        value_490 = local_t2p_l13041_4f867d14ef_3.get()
                        _roots.operands[-1].append(value_490)
                        value_491 = _storage._copy_37f69ecb266d05(value_490, False)
                        _roots.operands[-1].append(value_491)
                        value_492 = _Cell(value_491)
                        _roots.operands[-1].append(value_492)
                        def value_493(capture0, capture1):
                            def invoke():
                                return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77(state, capture0, capture1)
                            def clone():
                                value_494 = capture0.get()
                                value_495 = _storage._copy_37f69ecb266d05(value_494, True)
                                value_496 = _Cell(value_495)
                                value_497 = capture1.get()
                                value_498 = _storage._copy_37f69ecb266d05(value_497, True)
                                value_499 = _Cell(value_498)
                                return value_493(value_496, value_499)
                            return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77), (state, capture0, capture1,))
                        value_500 = _roots.keep(value_493(value_489, value_492))
                        value_501 = _Cell(value_500)
                        _roots.operands[-1].append(value_501)
                        value_502 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_485, value_486, value_501)
                        _roots.operands[-1].append(value_502)
                else:
                    pass
            with _roots.heap.statement_context:
                value_503 = local_t2p_l13041_4f867d14ef_3.get()
                _roots.operands[-1].append(value_503)
                value_504 = _storage._copy_37f69ecb266d05(value_503, False)
                _roots.operands[-1].append(value_504)
                value_505 = _Cell(value_504)
                _roots.operands[-1].append(value_505)
                value_506 = _Cell("role")
                _roots.operands[-1].append(value_506)
                value_507 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_505, value_506)
                _roots.operands[-1].append(value_507)
                value_508 = _Cell(value_507)
                _roots.operands[-1].append(value_508)
                value_509 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_508)
                if value_509:
                    with _roots.heap.statement_context:
                        value_510 = local_t2p_l13039_81f5de0b47_1.get()
                        _roots.operands[-1].append(value_510)
                        value_511 = _storage._copy_37f69ecb266d05(value_510, False)
                        _roots.operands[-1].append(value_511)
                        value_512 = _Cell(value_511)
                        _roots.operands[-1].append(value_512)
                        value_513 = _Cell("setRole")
                        _roots.operands[-1].append(value_513)
                        value_514 = local_t2p_l13040_7d029fa308_2.get()
                        _roots.operands[-1].append(value_514)
                        value_515 = _storage._copy_37f69ecb266d05(value_514, False)
                        _roots.operands[-1].append(value_515)
                        value_516 = _Cell(value_515)
                        _roots.operands[-1].append(value_516)
                        value_517 = local_t2p_l13041_4f867d14ef_3.get()
                        _roots.operands[-1].append(value_517)
                        value_518 = _storage._copy_37f69ecb266d05(value_517, False)
                        _roots.operands[-1].append(value_518)
                        value_519 = _Cell(value_518)
                        _roots.operands[-1].append(value_519)
                        def value_520(capture0, capture1):
                            def invoke():
                                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203(state, capture0, capture1)
                            def clone():
                                value_521 = capture0.get()
                                value_522 = _storage._copy_37f69ecb266d05(value_521, True)
                                value_523 = _Cell(value_522)
                                value_524 = capture1.get()
                                value_525 = _storage._copy_37f69ecb266d05(value_524, True)
                                value_526 = _Cell(value_525)
                                return value_520(value_523, value_526)
                            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203), (state, capture0, capture1,))
                        value_527 = _roots.keep(value_520(value_516, value_519))
                        value_528 = _Cell(value_527)
                        _roots.operands[-1].append(value_528)
                        value_529 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_512, value_513, value_528)
                        _roots.operands[-1].append(value_529)
                else:
                    pass
            with _roots.heap.statement_context:
                value_530 = local_t2p_l13041_4f867d14ef_3.get()
                _roots.operands[-1].append(value_530)
                value_531 = _storage._copy_37f69ecb266d05(value_530, False)
                _roots.operands[-1].append(value_531)
                value_532 = _Cell(value_531)
                _roots.operands[-1].append(value_532)
                value_533 = _Cell("type")
                _roots.operands[-1].append(value_533)
                value_534 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_532, value_533)
                _roots.operands[-1].append(value_534)
                value_535 = _Cell(value_534)
                _roots.operands[-1].append(value_535)
                value_536 = _Cell("palette")
                _roots.operands[-1].append(value_536)
                value_537 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_536)
                _roots.operands[-1].append(value_537)
                value_538 = _Cell(value_537)
                _roots.operands[-1].append(value_538)
                value_539 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_535, value_538)
                value_540 = value_539
                if not value_539:
                    value_541 = local_t2p_l13041_4f867d14ef_3.get()
                    _roots.operands[-1].append(value_541)
                    value_542 = _storage._copy_37f69ecb266d05(value_541, False)
                    _roots.operands[-1].append(value_542)
                    value_543 = _Cell(value_542)
                    _roots.operands[-1].append(value_543)
                    value_544 = _Cell("type")
                    _roots.operands[-1].append(value_544)
                    value_545 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_543, value_544)
                    _roots.operands[-1].append(value_545)
                    value_546 = _Cell(value_545)
                    _roots.operands[-1].append(value_546)
                    value_547 = _Cell("header")
                    _roots.operands[-1].append(value_547)
                    value_548 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_547)
                    _roots.operands[-1].append(value_548)
                    value_549 = _Cell(value_548)
                    _roots.operands[-1].append(value_549)
                    value_550 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_546, value_549)
                    value_540 = value_550
                if value_540:
                    with _roots.heap.statement_context:
                        value_551 = local_t2p_l13039_81f5de0b47_1.get()
                        _roots.operands[-1].append(value_551)
                        value_552 = _storage._copy_37f69ecb266d05(value_551, False)
                        _roots.operands[-1].append(value_552)
                        value_553 = _Cell(value_552)
                        _roots.operands[-1].append(value_553)
                        value_554 = _Cell("setCustomType")
                        _roots.operands[-1].append(value_554)
                        value_555 = local_t2p_l13040_7d029fa308_2.get()
                        _roots.operands[-1].append(value_555)
                        value_556 = _storage._copy_37f69ecb266d05(value_555, False)
                        _roots.operands[-1].append(value_556)
                        value_557 = _Cell(value_556)
                        _roots.operands[-1].append(value_557)
                        value_558 = local_t2p_l13041_4f867d14ef_3.get()
                        _roots.operands[-1].append(value_558)
                        value_559 = _storage._copy_37f69ecb266d05(value_558, False)
                        _roots.operands[-1].append(value_559)
                        value_560 = _Cell(value_559)
                        _roots.operands[-1].append(value_560)
                        def value_561(capture0, capture1):
                            def invoke():
                                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3(state, capture0, capture1)
                            def clone():
                                value_562 = capture0.get()
                                value_563 = _storage._copy_37f69ecb266d05(value_562, True)
                                value_564 = _Cell(value_563)
                                value_565 = capture1.get()
                                value_566 = _storage._copy_37f69ecb266d05(value_565, True)
                                value_567 = _Cell(value_566)
                                return value_561(value_564, value_567)
                            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3), (state, capture0, capture1,))
                        value_568 = _roots.keep(value_561(value_557, value_560))
                        value_569 = _Cell(value_568)
                        _roots.operands[-1].append(value_569)
                        value_570 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_553, value_554, value_569)
                        _roots.operands[-1].append(value_570)
                else:
                    pass
            with _roots.heap.statement_context:
                value_571 = local_t2p_l13041_4f867d14ef_3.get()
                _roots.operands[-1].append(value_571)
                value_572 = _storage._copy_37f69ecb266d05(value_571, False)
                _roots.operands[-1].append(value_572)
                value_573 = _Cell(value_572)
                _roots.operands[-1].append(value_573)
                value_574 = _Cell("badge")
                _roots.operands[-1].append(value_574)
                value_575 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_573, value_574)
                _roots.operands[-1].append(value_575)
                value_576 = _Cell(value_575)
                _roots.operands[-1].append(value_576)
                value_577 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_576)
                if value_577:
                    with _roots.heap.statement_context:
                        value_578 = local_t2p_l13039_81f5de0b47_1.get()
                        _roots.operands[-1].append(value_578)
                        value_579 = _storage._copy_37f69ecb266d05(value_578, False)
                        _roots.operands[-1].append(value_579)
                        value_580 = _Cell(value_579)
                        _roots.operands[-1].append(value_580)
                        value_581 = _Cell("setBadge")
                        _roots.operands[-1].append(value_581)
                        value_582 = local_t2p_l13040_7d029fa308_2.get()
                        _roots.operands[-1].append(value_582)
                        value_583 = _storage._copy_37f69ecb266d05(value_582, False)
                        _roots.operands[-1].append(value_583)
                        value_584 = _Cell(value_583)
                        _roots.operands[-1].append(value_584)
                        value_585 = local_t2p_l13041_4f867d14ef_3.get()
                        _roots.operands[-1].append(value_585)
                        value_586 = _storage._copy_37f69ecb266d05(value_585, False)
                        _roots.operands[-1].append(value_586)
                        value_587 = _Cell(value_586)
                        _roots.operands[-1].append(value_587)
                        def value_588(capture0, capture1):
                            def invoke():
                                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a(state, capture0, capture1)
                            def clone():
                                value_589 = capture0.get()
                                value_590 = _storage._copy_37f69ecb266d05(value_589, True)
                                value_591 = _Cell(value_590)
                                value_592 = capture1.get()
                                value_593 = _storage._copy_37f69ecb266d05(value_592, True)
                                value_594 = _Cell(value_593)
                                return value_588(value_591, value_594)
                            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a), (state, capture0, capture1,))
                        value_595 = _roots.keep(value_588(value_584, value_587))
                        value_596 = _Cell(value_595)
                        _roots.operands[-1].append(value_596)
                        value_597 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_580, value_581, value_596)
                        _roots.operands[-1].append(value_597)
                else:
                    pass
            with _roots.heap.statement_context:
                value_598 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_598)
                _roots.operands[0].append(value_598)
                return value_598
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l13178_3e6e14e46c_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l13178_3e6e14e46c_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4(state, local_t2p_l13207_03d2a602da_0, local_t2p_l13208_39b26aacac_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4, unit_51fda80c043a, unit_94fcf8ebe408
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4 = True
    with state._heap.frame(state, (local_t2p_l13207_03d2a602da_0, local_t2p_l13208_39b26aacac_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13208_39b26aacac_1.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13207_03d2a602da_0.get()
                        _roots.operands[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_9)
                        if value_10:
                            value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                            _roots.operands[-1].append(value_12)
                            value_11 = value_12
                        else:
                            value_13 = local_t2p_l13207_03d2a602da_0.get()
                            _roots.operands[-1].append(value_13)
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                            _roots.operands[-1].append(value_15)
                            value_11 = value_15
                        value_16 = _Cell(value_11)
                        _roots.operands[-1].append(value_16)
                        value_17 = _roots.keep(_Vector([value_5, value_16], 2))
                        local_t2p_l13209_ab9fc41d38_17 = _roots.bind(_Cell(value_17))
                    value_19 = _roots.keep(local_t2p_l13209_ab9fc41d38_17)
                    value_20 = _roots.keep(value_19)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18(state, local_t2p_l13218_8d044469d3_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18, unit_232313f05355, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18 = True
    with state._heap.frame(state, (local_t2p_l13218_8d044469d3_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l13218_8d044469d3_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l13218_8d044469d3_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                value_10 = value_9 + 1.0
                if value_2 is not None:
                    raise value_2
                value_3._cell(6).value = value_10
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("commandId")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l13218_8d044469d3_0.get()
                        _roots.operands[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_13, value_19], 2))
                        local_t2p_l13219_dec0c15b01_20 = _roots.bind(_Cell(value_20))
                    value_22 = _roots.keep(local_t2p_l13219_dec0c15b01_20)
                    value_23 = _roots.keep(value_22)
                _roots.operands[0].append(value_23)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24(state, local_t2p_l13237_581d35cbbe_0, local_t2p_l13238_ddd4b50c3b_1, local_t2p_l13239_8b6474d5fc_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24, unit_8bbb157562b1, unit_94fcf8ebe408, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24 = True
    with state._heap.frame(state, (local_t2p_l13237_581d35cbbe_0, local_t2p_l13238_ddd4b50c3b_1, local_t2p_l13239_8b6474d5fc_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = _Cell("groupId")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = local_t2p_l13237_581d35cbbe_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = local_t2p_l13238_ddd4b50c3b_1.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("items")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l13239_8b6474d5fc_2.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1(state, value_8, value_14, value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_6, value_19], 2))
                        local_t2p_l13240_2a9d40faa5_20 = _roots.bind(_Cell(value_20))
                    value_22 = _roots.keep(local_t2p_l13240_2a9d40faa5_20)
                    value_23 = _roots.keep(value_22)
                _roots.operands[0].append(value_23)
                return value_23
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0(state, local_t2p_l13328_a89f7f41bd_0, local_t2p_l13329_a09becc40f_1, local_t2p_l13330_37dca19115_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0, unit_232313f05355, unit_8bbb157562b1, unit_c88a2e835aed, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0 = True
    with state._heap.frame(state, (local_t2p_l13328_a89f7f41bd_0, local_t2p_l13329_a09becc40f_1, local_t2p_l13330_37dca19115_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13328_a89f7f41bd_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l13328_a89f7f41bd_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("prototype")
                _roots.operands[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_13, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b(state, value_5, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979(state, local_t2p_l13385_0bf502079d_0, local_t2p_l13386_b771aa970d_1, local_t2p_l13387_8691a2d76e_2) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979, unit_48c1dcfe8c6f, unit_628c875e6a60, unit_76da72ea933b, unit_8bbb157562b1, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979 = True
    with state._heap.frame(state, (local_t2p_l13385_0bf502079d_0, local_t2p_l13386_b771aa970d_1, local_t2p_l13387_8691a2d76e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13386_b771aa970d_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("groupsMap")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13387_8691a2d76e_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_9, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l13388_bd86274c5c_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l13388_bd86274c5c_13.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("find")
                _roots.operands[-1].append(value_18)
                def value_19():
                    def invoke():
                        return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9(state)
                    def clone():
                        return value_19()
                    return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9), (state, ))
                value_20 = _roots.keep(value_19())
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_17, value_18, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_23)
                value_25 = _roots.keep(not (value_24))
                if value_25:
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l13385_0bf502079d_0.get()
                        _roots.operands[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = (value_27._fields[8].get() if value_27._addressed & (1 << 8) else value_27._fields[8])
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell("set")
                        _roots.operands[-1].append(value_31)
                        value_32 = local_t2p_l13386_b771aa970d_1.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = local_t2p_l13387_8691a2d76e_2.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        def value_38(capture0, capture1):
                            def invoke():
                                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10(state, capture0, capture1)
                            def clone():
                                value_39 = capture0.get()
                                value_40 = _storage._copy_37f69ecb266d05(value_39, True)
                                value_41 = _Cell(value_40)
                                value_42 = capture1.get()
                                value_43 = _storage._copy_37f69ecb266d05(value_42, True)
                                value_44 = _Cell(value_43)
                                return value_38(value_41, value_44)
                            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10), (state, capture0, capture1,))
                        value_45 = _roots.keep(value_38(value_34, value_37))
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_30, value_31, value_46)
                        _roots.operands[-1].append(value_47)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value
