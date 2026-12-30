# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506 = False
def fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506"
    global _linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506, unit_6d494b0c8e2e, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506 = True
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l30_f4b3324412_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l31_c45a39a612_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_6)
                if value_7:
                    value_9 = local_t2p_l30_f4b3324412_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[10].get() if value_10._addressed & (1 << 10) else value_10._fields[10])
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l31_c45a39a612_1.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_12, value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell("checked")
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                    _stmt_stack[-1].append(value_18)
                    value_8 = value_18
                else:
                    value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_19)
                    value_8 = value_19
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb = False
def fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb"
    global _linked_fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb, unit_0b1c3bff8510, unit_232313f05355, unit_35b2ab2ca7b5, unit_3d0c4d3b503e, unit_42844f8c6129, unit_48c1dcfe8c6f, unit_51fda80c043a, unit_5a475095fe6b, unit_628c875e6a60, unit_63d147cc25ef, unit_6d494b0c8e2e, unit_73e301235121, unit_76da72ea933b, unit_7b3fe7ddb961, unit_7d7329cf44ae, unit_8bbb157562b1, unit_94fcf8ebe408, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b1f6539e7382, unit_c2a8bed8a9b9, unit_c88a2e835aed, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_9 as unit_35b2ab2ca7b5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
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
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb = True
    with state._heap.frame(state, (local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    value_9 = local_t2p_l87_b8501ed3b0_3.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell("constructor")
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                    _stmt_stack[-1].append(value_12)
                    value_8 = value_12
                else:
                    value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_13)
                    value_8 = value_13
                value_14 = _Cell(value_8)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l84_b80febd6a6_0.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_14, value_18)
                value_20 = not (value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Invalid item")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l86_e42fdd540d_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("Lt")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_24, value_27, value_28)
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l86_e42fdd540d_2.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_33)
                        value_35 = "Position " + value_34
                        value_36 = value_35 + " cannot be less than 0"
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_31, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_39)
                        _stmt_stack[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l85_d19e62c43f_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("getItemCount")
                _stmt_stack[-1].append(value_43)
                def value_44():
                    def invoke():
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846(state)
                    def clone():
                        return value_44()
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846), (state, ))
                value_45 = _roots.keep(value_44())
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_42, value_43, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l88_53a4f681e3_47 = value_47
                _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l86_e42fdd540d_2.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l88_53a4f681e3_47
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("Gt")
                _stmt_stack[-1].append(value_53)
                value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_50, value_52, value_53)
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l86_e42fdd540d_2.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_58)
                        value_60 = "Position " + value_59
                        value_61 = value_60 + " cannot be greater than the total MenuItem count"
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_56, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_64)
                        _stmt_stack[-1].append(value_65)
                        _roots.operands[0].append(value_65)
                        return value_65
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("type")
                _stmt_stack[-1].append(value_68)
                value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                local_t2p_l89_8ab40717a2_69 = _roots.bind(_Cell(value_69))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_71 = local_t2p_l89_8ab40717a2_69.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("separator")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_72, value_75)
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l85_d19e62c43f_1.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("insertSeparator")
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l86_e42fdd540d_2.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        def value_82(capture0):
                            def invoke():
                                return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11(state, capture0)
                            def clone():
                                value_83 = capture0.get()
                                value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                                value_85 = _Cell(value_84)
                                return value_82(value_85)
                            return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11), (state, capture0,))
                        value_86 = _roots.keep(value_82(value_81))
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_78, value_79, value_87)
                        _stmt_stack[-1].append(value_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_89 = local_t2p_l89_8ab40717a2_69.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("radio")
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_90, value_93)
                        if value_94:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l87_b8501ed3b0_3.get()
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell("overrideReadOnlyProperty")
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l84_b80febd6a6_0.get()
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l85_d19e62c43f_1.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = local_t2p_l86_e42fdd540d_2.get()
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    def value_104(capture0, capture1, capture2):
                                        def invoke():
                                            return fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24(state, capture0, capture1, capture2)
                                        def clone():
                                            value_105 = capture0.get()
                                            value_106 = _Cell(value_105)
                                            value_107 = capture1.get()
                                            value_108 = _storage._copy_e18b50ad06c684(value_107, True)
                                            value_109 = _Cell(value_108)
                                            value_110 = capture2.get()
                                            value_111 = _storage._copy_e18b50ad06c684(value_110, True)
                                            value_112 = _Cell(value_111)
                                            return value_104(value_106, value_109, value_112)
                                        return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24), (state, capture0, capture1, capture2,))
                                    value_113 = _roots.keep(value_104(value_99, value_101, value_103))
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_96, value_97, value_114)
                                    _stmt_stack[-1].append(value_115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l85_d19e62c43f_1.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("groupsMap")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_117, value_118)
                                    _stmt_stack[-1].append(value_119)
                                    local_t2p_l90_7eadb0def4_119 = _roots.bind(_Cell(value_119))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_121 = local_t2p_l87_b8501ed3b0_3.get()
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell("groupId")
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_122, value_123)
                                    _stmt_stack[-1].append(value_124)
                                    local_t2p_l91_73f9084c56_124 = _roots.bind(_Cell(value_124))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_126 = local_t2p_l90_7eadb0def4_119.get()
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = local_t2p_l91_73f9084c56_124.get()
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_127, value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_131)
                                    if value_132:
                                        def value_133():
                                            with _roots.heap.statement_context:
                                                value_134 = local_t2p_l90_7eadb0def4_119.get()
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = _Cell(value_134)
                                                _stmt_stack[-1].append(value_135)
                                                value_136 = local_t2p_l91_73f9084c56_124.get()
                                                _stmt_stack[-1].append(value_136)
                                                value_137 = _Cell(value_136)
                                                _stmt_stack[-1].append(value_137)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_138 = _Vector([], 0)
                                                        local_t2p_l92_887e886a3b_138 = _roots.bind(_Cell(value_138))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_140 = _roots.keep(local_t2p_l92_887e886a3b_138)
                                                    value_141 = value_140
                                                value_142 = _Cell(value_141)
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_142)
                                                _stmt_stack[-1].append(value_143)
                                                value_144 = _Cell(value_143)
                                                _stmt_stack[-1].append(value_144)
                                                value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSetKey_350698____68f7571244(state, value_135, value_137, value_144)
                                        value_133()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_146 = local_t2p_l85_d19e62c43f_1.get()
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell("groupsMap")
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_147, value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = local_t2p_l87_b8501ed3b0_3.get()
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell("groupId")
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_152, value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_150, value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell("push")
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = local_t2p_l87_b8501ed3b0_3.get()
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    def value_161(capture0):
                                        def invoke():
                                            return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7(state, capture0)
                                        def clone():
                                            value_162 = capture0.get()
                                            value_163 = _storage._copy_e18b50ad06c684(value_162, True)
                                            value_164 = _Cell(value_163)
                                            return value_161(value_164)
                                        return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7), (state, capture0,))
                                    value_165 = _roots.keep(value_161(value_160))
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_157, value_158, value_166)
                                    _stmt_stack[-1].append(value_167)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_168 = local_t2p_l84_b80febd6a6_0.get()
                                    _stmt_stack[-1].append(value_168)
                                    if value_168 is None:
                                        raise PortableFault(1, None)
                                    value_169 = value_168.get()
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = (value_169._fields[8].get() if value_169._addressed & (1 << 8) else value_169._fields[8])
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell("set")
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = local_t2p_l87_b8501ed3b0_3.get()
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell(value_173)
                                    _stmt_stack[-1].append(value_174)
                                    def value_175(capture0):
                                        def invoke():
                                            return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be(state, capture0)
                                        def clone():
                                            value_176 = capture0.get()
                                            value_177 = _storage._copy_e18b50ad06c684(value_176, True)
                                            value_178 = _Cell(value_177)
                                            return value_175(value_178)
                                        return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be), (state, capture0,))
                                    value_179 = _roots.keep(value_175(value_174))
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_171, value_172, value_180)
                                    _stmt_stack[-1].append(value_181)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_182 = local_t2p_l87_b8501ed3b0_3.get()
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _Cell("checked")
                                    _stmt_stack[-1].append(value_184)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_185 = _Cell("enumerable")
                                            value_186 = _Cell("get")
                                            value_187 = _Cell("set")
                                            value_188 = _Vector([value_185, value_186, value_187], 3)
                                            local_t2p_l93_bae8f70828_188 = _roots.bind(_Cell(value_188))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_190 = _roots.keep(local_t2p_l93_bae8f70828_188)
                                        value_191 = value_190
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_193 = _Cell(True)
                                            _stmt_stack[-1].append(value_193)
                                            value_194 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_193)
                                            _stmt_stack[-1].append(value_194)
                                            value_195 = _Cell(value_194)
                                            _stmt_stack[-1].append(value_195)
                                            value_196 = _Cell("get")
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_197)
                                            value_198 = _Cell("()=>c.get(e)")
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = local_t2p_l84_b80febd6a6_0.get()
                                            _stmt_stack[-1].append(value_199)
                                            value_200 = _Cell(value_199)
                                            _stmt_stack[-1].append(value_200)
                                            value_201 = local_t2p_l87_b8501ed3b0_3.get()
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = _Cell(value_201)
                                            _stmt_stack[-1].append(value_202)
                                            def value_203(capture0, capture1):
                                                def invoke(argument2, argument3):
                                                    return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    value_204 = capture0.get()
                                                    value_205 = _Cell(value_204)
                                                    value_206 = capture1.get()
                                                    value_207 = _storage._copy_e18b50ad06c684(value_206, True)
                                                    value_208 = _Cell(value_207)
                                                    return value_203(value_205, value_208)
                                                return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76), (state, capture0, capture1,))
                                            value_209 = _roots.keep(value_203(value_200, value_202))
                                            value_210 = _Cell(value_209)
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_196, value_197, value_198, value_210)
                                            _stmt_stack[-1].append(value_211)
                                            value_212 = _Cell(value_211)
                                            _stmt_stack[-1].append(value_212)
                                            value_213 = _Cell("set")
                                            _stmt_stack[-1].append(value_213)
                                            value_214 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_214)
                                            value_215 = _Cell("()=>{for(const t of this.groupsMap[e.groupId])t!==e&&c.set(t,!1);c.set(e,!0)}")
                                            _stmt_stack[-1].append(value_215)
                                            value_216 = local_t2p_l84_b80febd6a6_0.get()
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = _Cell(value_216)
                                            _stmt_stack[-1].append(value_217)
                                            value_218 = local_t2p_l85_d19e62c43f_1.get()
                                            _stmt_stack[-1].append(value_218)
                                            value_219 = _Cell(value_218)
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = local_t2p_l87_b8501ed3b0_3.get()
                                            _stmt_stack[-1].append(value_220)
                                            value_221 = _Cell(value_220)
                                            _stmt_stack[-1].append(value_221)
                                            def value_222(capture0, capture1, capture2):
                                                def invoke(argument3, argument4):
                                                    return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_223 = capture0.get()
                                                    value_224 = _Cell(value_223)
                                                    value_225 = capture1.get()
                                                    value_226 = _storage._copy_e18b50ad06c684(value_225, True)
                                                    value_227 = _Cell(value_226)
                                                    value_228 = capture2.get()
                                                    value_229 = _storage._copy_e18b50ad06c684(value_228, True)
                                                    value_230 = _Cell(value_229)
                                                    return value_222(value_224, value_227, value_230)
                                                return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a), (state, capture0, capture1, capture2,))
                                            value_231 = _roots.keep(value_222(value_217, value_219, value_221))
                                            value_232 = _Cell(value_231)
                                            _stmt_stack[-1].append(value_232)
                                            value_233 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_213, value_214, value_215, value_232)
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = _Cell(value_233)
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = _roots.keep(_Vector([value_195, value_212, value_234], 3))
                                            local_t2p_l94_457d2acd90_235 = _roots.bind(_Cell(value_235))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_237 = _roots.keep(local_t2p_l94_457d2acd90_235)
                                        value_238 = value_237
                                    value_239 = _Cell(value_238)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_192, value_239)
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = _Cell(value_240)
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_183, value_184, value_241)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_243 = local_t2p_l85_d19e62c43f_1.get()
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = _Cell(value_243)
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = _Cell("insertRadioItem")
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = local_t2p_l86_e42fdd540d_2.get()
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = _Cell(value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = local_t2p_l87_b8501ed3b0_3.get()
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = _Cell(value_248)
                                    _stmt_stack[-1].append(value_249)
                                    def value_250(capture0, capture1):
                                        def invoke():
                                            return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded(state, capture0, capture1)
                                        def clone():
                                            value_251 = capture0.get()
                                            value_252 = _storage._copy_e18b50ad06c684(value_251, True)
                                            value_253 = _Cell(value_252)
                                            value_254 = capture1.get()
                                            value_255 = _storage._copy_e18b50ad06c684(value_254, True)
                                            value_256 = _Cell(value_255)
                                            return value_250(value_253, value_256)
                                        return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded), (state, capture0, capture1,))
                                    value_257 = _roots.keep(value_250(value_247, value_249))
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_244, value_245, value_258)
                                    _stmt_stack[-1].append(value_259)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                value_260 = local_t2p_l89_8ab40717a2_69.get()
                                _stmt_stack[-1].append(value_260)
                                value_261 = _Cell(value_260)
                                _stmt_stack[-1].append(value_261)
                                value_262 = _Cell("submenu")
                                _stmt_stack[-1].append(value_262)
                                value_263 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_262)
                                _stmt_stack[-1].append(value_263)
                                value_264 = _Cell(value_263)
                                _stmt_stack[-1].append(value_264)
                                value_265 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_261, value_264)
                                value_266 = value_265
                                if not value_265:
                                    value_267 = local_t2p_l89_8ab40717a2_69.get()
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = _Cell(value_267)
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = _Cell("palette")
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_269)
                                    _stmt_stack[-1].append(value_270)
                                    value_271 = _Cell(value_270)
                                    _stmt_stack[-1].append(value_271)
                                    value_272 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_268, value_271)
                                    value_266 = value_272
                                if value_266:
                                    _stmt_stack.append([])
                                    try:
                                        value_273 = local_t2p_l85_d19e62c43f_1.get()
                                        _stmt_stack[-1].append(value_273)
                                        value_274 = _Cell(value_273)
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = _Cell("insertSubMenu")
                                        _stmt_stack[-1].append(value_275)
                                        value_276 = local_t2p_l86_e42fdd540d_2.get()
                                        _stmt_stack[-1].append(value_276)
                                        value_277 = _Cell(value_276)
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = local_t2p_l87_b8501ed3b0_3.get()
                                        _stmt_stack[-1].append(value_278)
                                        value_279 = _Cell(value_278)
                                        _stmt_stack[-1].append(value_279)
                                        def value_280(capture0, capture1):
                                            def invoke():
                                                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4(state, capture0, capture1)
                                            def clone():
                                                value_281 = capture0.get()
                                                value_282 = _storage._copy_e18b50ad06c684(value_281, True)
                                                value_283 = _Cell(value_282)
                                                value_284 = capture1.get()
                                                value_285 = _storage._copy_e18b50ad06c684(value_284, True)
                                                value_286 = _Cell(value_285)
                                                return value_280(value_283, value_286)
                                            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4), (state, capture0, capture1,))
                                        value_287 = _roots.keep(value_280(value_277, value_279))
                                        value_288 = _Cell(value_287)
                                        _stmt_stack[-1].append(value_288)
                                        value_289 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_274, value_275, value_288)
                                        _stmt_stack[-1].append(value_289)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_290 = local_t2p_l89_8ab40717a2_69.get()
                                        _stmt_stack[-1].append(value_290)
                                        value_291 = _Cell(value_290)
                                        _stmt_stack[-1].append(value_291)
                                        value_292 = _Cell("checkbox")
                                        _stmt_stack[-1].append(value_292)
                                        value_293 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_292)
                                        _stmt_stack[-1].append(value_293)
                                        value_294 = _Cell(value_293)
                                        _stmt_stack[-1].append(value_294)
                                        value_295 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_291, value_294)
                                        if value_295:
                                            def value_296():
                                                with _roots.heap.statement_context:
                                                    value_297 = local_t2p_l85_d19e62c43f_1.get()
                                                    _stmt_stack[-1].append(value_297)
                                                    value_298 = _Cell(value_297)
                                                    _stmt_stack[-1].append(value_298)
                                                    value_299 = _Cell("insertCheckItem")
                                                    _stmt_stack[-1].append(value_299)
                                                    value_300 = local_t2p_l86_e42fdd540d_2.get()
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = _Cell(value_300)
                                                    _stmt_stack[-1].append(value_301)
                                                    value_302 = local_t2p_l87_b8501ed3b0_3.get()
                                                    _stmt_stack[-1].append(value_302)
                                                    value_303 = _Cell(value_302)
                                                    _stmt_stack[-1].append(value_303)
                                                    def value_304(capture0, capture1):
                                                        def invoke():
                                                            return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256(state, capture0, capture1)
                                                        def clone():
                                                            value_305 = capture0.get()
                                                            value_306 = _storage._copy_e18b50ad06c684(value_305, True)
                                                            value_307 = _Cell(value_306)
                                                            value_308 = capture1.get()
                                                            value_309 = _storage._copy_e18b50ad06c684(value_308, True)
                                                            value_310 = _Cell(value_309)
                                                            return value_304(value_307, value_310)
                                                        return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256), (state, capture0, capture1,))
                                                    value_311 = _roots.keep(value_304(value_301, value_303))
                                                    value_312 = _Cell(value_311)
                                                    _stmt_stack[-1].append(value_312)
                                                    value_313 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_298, value_299, value_312)
                                                    _stmt_stack[-1].append(value_313)
                                            value_296()
                                        else:
                                            def value_314():
                                                with _roots.heap.statement_context:
                                                    value_315 = local_t2p_l89_8ab40717a2_69.get()
                                                    _stmt_stack[-1].append(value_315)
                                                    value_316 = _Cell(value_315)
                                                    _stmt_stack[-1].append(value_316)
                                                    value_317 = _Cell("normal")
                                                    _stmt_stack[-1].append(value_317)
                                                    value_318 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_317)
                                                    _stmt_stack[-1].append(value_318)
                                                    value_319 = _Cell(value_318)
                                                    _stmt_stack[-1].append(value_319)
                                                    value_320 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_316, value_319)
                                                    value_321 = value_320
                                                    if not value_320:
                                                        value_322 = local_t2p_l89_8ab40717a2_69.get()
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = _Cell(value_322)
                                                        _stmt_stack[-1].append(value_323)
                                                        value_324 = _Cell("header")
                                                        _stmt_stack[-1].append(value_324)
                                                        value_325 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = _Cell(value_325)
                                                        _stmt_stack[-1].append(value_326)
                                                        value_327 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_323, value_326)
                                                        value_321 = value_327
                                                    if value_321:
                                                        with _roots.heap.statement_context:
                                                            value_328 = local_t2p_l85_d19e62c43f_1.get()
                                                            _stmt_stack[-1].append(value_328)
                                                            value_329 = _Cell(value_328)
                                                            _stmt_stack[-1].append(value_329)
                                                            value_330 = _Cell("insertItem")
                                                            _stmt_stack[-1].append(value_330)
                                                            value_331 = local_t2p_l86_e42fdd540d_2.get()
                                                            _stmt_stack[-1].append(value_331)
                                                            value_332 = _Cell(value_331)
                                                            _stmt_stack[-1].append(value_332)
                                                            value_333 = local_t2p_l87_b8501ed3b0_3.get()
                                                            _stmt_stack[-1].append(value_333)
                                                            value_334 = _Cell(value_333)
                                                            _stmt_stack[-1].append(value_334)
                                                            def value_335(capture0, capture1):
                                                                def invoke():
                                                                    return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d(state, capture0, capture1)
                                                                def clone():
                                                                    value_336 = capture0.get()
                                                                    value_337 = _storage._copy_e18b50ad06c684(value_336, True)
                                                                    value_338 = _Cell(value_337)
                                                                    value_339 = capture1.get()
                                                                    value_340 = _storage._copy_e18b50ad06c684(value_339, True)
                                                                    value_341 = _Cell(value_340)
                                                                    return value_335(value_338, value_341)
                                                                return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d), (state, capture0, capture1,))
                                                            value_342 = _roots.keep(value_335(value_332, value_334))
                                                            value_343 = _Cell(value_342)
                                                            _stmt_stack[-1].append(value_343)
                                                            value_344 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_329, value_330, value_343)
                                                            _stmt_stack[-1].append(value_344)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_345 = _Cell("t2p: Electron Menu insert requires an admitted item type")
                                                            _stmt_stack[-1].append(value_345)
                                                            value_346 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_345)
                                                            _stmt_stack[-1].append(value_346)
                                                            raise _Return(value_346)
                                            value_314()
            _stmt_stack.append([])
            try:
                value_347 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_347)
                value_348 = _Cell(value_347)
                _stmt_stack[-1].append(value_348)
                value_349 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_349)
                value_350 = local_t2p_l85_d19e62c43f_1.get()
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell(value_350)
                _stmt_stack[-1].append(value_351)
                def value_352(capture0):
                    def invoke():
                        return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955(state, capture0)
                    def clone():
                        value_353 = capture0.get()
                        value_354 = _storage._copy_e18b50ad06c684(value_353, True)
                        value_355 = _Cell(value_354)
                        return value_352(value_355)
                    return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955), (state, capture0,))
                value_356 = _roots.keep(value_352(value_351))
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_348, value_349, value_357)
                _stmt_stack[-1].append(value_358)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_359 = local_t2p_l85_d19e62c43f_1.get()
                _stmt_stack[-1].append(value_359)
                value_360 = _Cell(value_359)
                _stmt_stack[-1].append(value_360)
                value_361 = _Cell("items")
                _stmt_stack[-1].append(value_361)
                value_362 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_360, value_361)
                _stmt_stack[-1].append(value_362)
                value_363 = _Cell(value_362)
                _stmt_stack[-1].append(value_363)
                value_364 = _Cell("splice")
                _stmt_stack[-1].append(value_364)
                value_365 = local_t2p_l86_e42fdd540d_2.get()
                _stmt_stack[-1].append(value_365)
                value_366 = _Cell(value_365)
                _stmt_stack[-1].append(value_366)
                value_367 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_367)
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                def value_369(capture0, capture1):
                    def invoke():
                        return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5(state, capture0, capture1)
                    def clone():
                        value_370 = capture0.get()
                        value_371 = _storage._copy_e18b50ad06c684(value_370, True)
                        value_372 = _Cell(value_371)
                        value_373 = capture1.get()
                        value_374 = _storage._copy_e18b50ad06c684(value_373, True)
                        value_375 = _Cell(value_374)
                        return value_369(value_372, value_375)
                    return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5), (state, capture0, capture1,))
                value_376 = _roots.keep(value_369(value_366, value_368))
                value_377 = _Cell(value_376)
                _stmt_stack[-1].append(value_377)
                value_378 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_363, value_364, value_377)
                _stmt_stack[-1].append(value_378)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_379 = local_t2p_l85_d19e62c43f_1.get()
                _stmt_stack[-1].append(value_379)
                value_380 = _Cell(value_379)
                _stmt_stack[-1].append(value_380)
                value_381 = _Cell("commandsMap")
                _stmt_stack[-1].append(value_381)
                value_382 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_380, value_381)
                _stmt_stack[-1].append(value_382)
                value_383 = _Cell(value_382)
                _stmt_stack[-1].append(value_383)
                value_384 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_384)
                value_385 = _Cell(value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell("commandId")
                _stmt_stack[-1].append(value_386)
                value_387 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_385, value_386)
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSetKey_350698____68f7571244(state, value_383, value_388, value_390)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_392 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_392)
                value_393 = _Cell(value_392)
                _stmt_stack[-1].append(value_393)
                value_394 = _Cell("toolTip")
                _stmt_stack[-1].append(value_394)
                value_395 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_393, value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = _Cell(value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_396)
                if value_397:
                    _stmt_stack.append([])
                    try:
                        value_398 = local_t2p_l85_d19e62c43f_1.get()
                        _stmt_stack[-1].append(value_398)
                        value_399 = _Cell(value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = _Cell("setToolTip")
                        _stmt_stack[-1].append(value_400)
                        value_401 = local_t2p_l86_e42fdd540d_2.get()
                        _stmt_stack[-1].append(value_401)
                        value_402 = _Cell(value_401)
                        _stmt_stack[-1].append(value_402)
                        value_403 = local_t2p_l87_b8501ed3b0_3.get()
                        _stmt_stack[-1].append(value_403)
                        value_404 = _Cell(value_403)
                        _stmt_stack[-1].append(value_404)
                        def value_405(capture0, capture1):
                            def invoke():
                                return unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f(state, capture0, capture1)
                            def clone():
                                value_406 = capture0.get()
                                value_407 = _storage._copy_e18b50ad06c684(value_406, True)
                                value_408 = _Cell(value_407)
                                value_409 = capture1.get()
                                value_410 = _storage._copy_e18b50ad06c684(value_409, True)
                                value_411 = _Cell(value_410)
                                return value_405(value_408, value_411)
                            return _Function(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f, invoke, clone, state._function_code(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f), (state, capture0, capture1,))
                        value_412 = _roots.keep(value_405(value_402, value_404))
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_399, value_400, value_413)
                        _stmt_stack[-1].append(value_414)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_415 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_415)
                value_416 = _Cell(value_415)
                _stmt_stack[-1].append(value_416)
                value_417 = _Cell("icon")
                _stmt_stack[-1].append(value_417)
                value_418 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_416, value_417)
                _stmt_stack[-1].append(value_418)
                value_419 = _Cell(value_418)
                _stmt_stack[-1].append(value_419)
                value_420 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_419)
                if value_420:
                    _stmt_stack.append([])
                    try:
                        value_421 = local_t2p_l85_d19e62c43f_1.get()
                        _stmt_stack[-1].append(value_421)
                        value_422 = _Cell(value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = _Cell("setIcon")
                        _stmt_stack[-1].append(value_423)
                        value_424 = local_t2p_l86_e42fdd540d_2.get()
                        _stmt_stack[-1].append(value_424)
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        value_426 = local_t2p_l87_b8501ed3b0_3.get()
                        _stmt_stack[-1].append(value_426)
                        value_427 = _Cell(value_426)
                        _stmt_stack[-1].append(value_427)
                        def value_428(capture0, capture1):
                            def invoke():
                                return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77(state, capture0, capture1)
                            def clone():
                                value_429 = capture0.get()
                                value_430 = _storage._copy_e18b50ad06c684(value_429, True)
                                value_431 = _Cell(value_430)
                                value_432 = capture1.get()
                                value_433 = _storage._copy_e18b50ad06c684(value_432, True)
                                value_434 = _Cell(value_433)
                                return value_428(value_431, value_434)
                            return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77), (state, capture0, capture1,))
                        value_435 = _roots.keep(value_428(value_425, value_427))
                        value_436 = _Cell(value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_422, value_423, value_436)
                        _stmt_stack[-1].append(value_437)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_438 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_438)
                value_439 = _Cell(value_438)
                _stmt_stack[-1].append(value_439)
                value_440 = _Cell("role")
                _stmt_stack[-1].append(value_440)
                value_441 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_439, value_440)
                _stmt_stack[-1].append(value_441)
                value_442 = _Cell(value_441)
                _stmt_stack[-1].append(value_442)
                value_443 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_442)
                if value_443:
                    _stmt_stack.append([])
                    try:
                        value_444 = local_t2p_l85_d19e62c43f_1.get()
                        _stmt_stack[-1].append(value_444)
                        value_445 = _Cell(value_444)
                        _stmt_stack[-1].append(value_445)
                        value_446 = _Cell("setRole")
                        _stmt_stack[-1].append(value_446)
                        value_447 = local_t2p_l86_e42fdd540d_2.get()
                        _stmt_stack[-1].append(value_447)
                        value_448 = _Cell(value_447)
                        _stmt_stack[-1].append(value_448)
                        value_449 = local_t2p_l87_b8501ed3b0_3.get()
                        _stmt_stack[-1].append(value_449)
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        def value_451(capture0, capture1):
                            def invoke():
                                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203(state, capture0, capture1)
                            def clone():
                                value_452 = capture0.get()
                                value_453 = _storage._copy_e18b50ad06c684(value_452, True)
                                value_454 = _Cell(value_453)
                                value_455 = capture1.get()
                                value_456 = _storage._copy_e18b50ad06c684(value_455, True)
                                value_457 = _Cell(value_456)
                                return value_451(value_454, value_457)
                            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203), (state, capture0, capture1,))
                        value_458 = _roots.keep(value_451(value_448, value_450))
                        value_459 = _Cell(value_458)
                        _stmt_stack[-1].append(value_459)
                        value_460 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_445, value_446, value_459)
                        _stmt_stack[-1].append(value_460)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_461 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_461)
                value_462 = _Cell(value_461)
                _stmt_stack[-1].append(value_462)
                value_463 = _Cell("type")
                _stmt_stack[-1].append(value_463)
                value_464 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_462, value_463)
                _stmt_stack[-1].append(value_464)
                value_465 = _Cell(value_464)
                _stmt_stack[-1].append(value_465)
                value_466 = _Cell("palette")
                _stmt_stack[-1].append(value_466)
                value_467 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_466)
                _stmt_stack[-1].append(value_467)
                value_468 = _Cell(value_467)
                _stmt_stack[-1].append(value_468)
                value_469 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_465, value_468)
                value_470 = value_469
                if not value_469:
                    value_471 = local_t2p_l87_b8501ed3b0_3.get()
                    _stmt_stack[-1].append(value_471)
                    value_472 = _Cell(value_471)
                    _stmt_stack[-1].append(value_472)
                    value_473 = _Cell("type")
                    _stmt_stack[-1].append(value_473)
                    value_474 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_472, value_473)
                    _stmt_stack[-1].append(value_474)
                    value_475 = _Cell(value_474)
                    _stmt_stack[-1].append(value_475)
                    value_476 = _Cell("header")
                    _stmt_stack[-1].append(value_476)
                    value_477 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_476)
                    _stmt_stack[-1].append(value_477)
                    value_478 = _Cell(value_477)
                    _stmt_stack[-1].append(value_478)
                    value_479 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_475, value_478)
                    value_470 = value_479
                if value_470:
                    _stmt_stack.append([])
                    try:
                        value_480 = local_t2p_l85_d19e62c43f_1.get()
                        _stmt_stack[-1].append(value_480)
                        value_481 = _Cell(value_480)
                        _stmt_stack[-1].append(value_481)
                        value_482 = _Cell("setCustomType")
                        _stmt_stack[-1].append(value_482)
                        value_483 = local_t2p_l86_e42fdd540d_2.get()
                        _stmt_stack[-1].append(value_483)
                        value_484 = _Cell(value_483)
                        _stmt_stack[-1].append(value_484)
                        value_485 = local_t2p_l87_b8501ed3b0_3.get()
                        _stmt_stack[-1].append(value_485)
                        value_486 = _Cell(value_485)
                        _stmt_stack[-1].append(value_486)
                        def value_487(capture0, capture1):
                            def invoke():
                                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3(state, capture0, capture1)
                            def clone():
                                value_488 = capture0.get()
                                value_489 = _storage._copy_e18b50ad06c684(value_488, True)
                                value_490 = _Cell(value_489)
                                value_491 = capture1.get()
                                value_492 = _storage._copy_e18b50ad06c684(value_491, True)
                                value_493 = _Cell(value_492)
                                return value_487(value_490, value_493)
                            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3), (state, capture0, capture1,))
                        value_494 = _roots.keep(value_487(value_484, value_486))
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        value_496 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_481, value_482, value_495)
                        _stmt_stack[-1].append(value_496)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_497 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_497)
                value_498 = _Cell(value_497)
                _stmt_stack[-1].append(value_498)
                value_499 = _Cell("badge")
                _stmt_stack[-1].append(value_499)
                value_500 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_498, value_499)
                _stmt_stack[-1].append(value_500)
                value_501 = _Cell(value_500)
                _stmt_stack[-1].append(value_501)
                value_502 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_501)
                if value_502:
                    _stmt_stack.append([])
                    try:
                        value_503 = local_t2p_l85_d19e62c43f_1.get()
                        _stmt_stack[-1].append(value_503)
                        value_504 = _Cell(value_503)
                        _stmt_stack[-1].append(value_504)
                        value_505 = _Cell("setBadge")
                        _stmt_stack[-1].append(value_505)
                        value_506 = local_t2p_l86_e42fdd540d_2.get()
                        _stmt_stack[-1].append(value_506)
                        value_507 = _Cell(value_506)
                        _stmt_stack[-1].append(value_507)
                        value_508 = local_t2p_l87_b8501ed3b0_3.get()
                        _stmt_stack[-1].append(value_508)
                        value_509 = _Cell(value_508)
                        _stmt_stack[-1].append(value_509)
                        def value_510(capture0, capture1):
                            def invoke():
                                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a(state, capture0, capture1)
                            def clone():
                                value_511 = capture0.get()
                                value_512 = _storage._copy_e18b50ad06c684(value_511, True)
                                value_513 = _Cell(value_512)
                                value_514 = capture1.get()
                                value_515 = _storage._copy_e18b50ad06c684(value_514, True)
                                value_516 = _Cell(value_515)
                                return value_510(value_513, value_516)
                            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a), (state, capture0, capture1,))
                        value_517 = _roots.keep(value_510(value_507, value_509))
                        value_518 = _Cell(value_517)
                        _stmt_stack[-1].append(value_518)
                        value_519 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_504, value_505, value_518)
                        _stmt_stack[-1].append(value_519)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_520 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_520)
                _roots.operands[0].append(value_520)
                return value_520
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l224_cf6aece5de_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l224_cf6aece5de_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4(state, local_t2p_l253_976a7ba71d_0, local_t2p_l254_9eb1c5a67d_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4, unit_94fcf8ebe408, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4 = True
    with state._heap.frame(state, (local_t2p_l253_976a7ba71d_0, local_t2p_l254_9eb1c5a67d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l254_9eb1c5a67d_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = local_t2p_l253_976a7ba71d_0.get()
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_7)
                        if value_8:
                            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                            _stmt_stack[-1].append(value_10)
                            value_9 = value_10
                        else:
                            value_11 = local_t2p_l253_976a7ba71d_0.get()
                            _stmt_stack[-1].append(value_11)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            _stmt_stack[-1].append(value_12)
                            value_9 = value_12
                        value_13 = _Cell(value_9)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _roots.keep(_Vector([value_4, value_13], 2))
                        local_t2p_l255_f3b5395029_14 = _roots.bind(_Cell(value_14))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l255_f3b5395029_14)
                    value_17 = value_16
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18(state, local_t2p_l264_f5e4a8caf5_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18, unit_51fda80c043a, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18 = True
    with state._heap.frame(state, (local_t2p_l264_f5e4a8caf5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l264_f5e4a8caf5_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l264_f5e4a8caf5_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                value_10 = value_9 + 1.0
                if value_2 is not None:
                    raise value_2
                value_3._cell(6).value = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("commandId")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l264_f5e4a8caf5_0.get()
                        _stmt_stack[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_13, value_19], 2))
                        local_t2p_l265_b22032509d_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l265_b22032509d_20)
                    value_23 = value_22
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24(state, local_t2p_l283_a60f7df81f_0, local_t2p_l284_dfa7d30a39_1, local_t2p_l285_2425caa580_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24, unit_51fda80c043a, unit_94fcf8ebe408, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24 = True
    with state._heap.frame(state, (local_t2p_l283_a60f7df81f_0, local_t2p_l284_dfa7d30a39_1, local_t2p_l285_2425caa580_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("groupId")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = local_t2p_l283_a60f7df81f_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l284_dfa7d30a39_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("items")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l285_2425caa580_2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1(state, value_8, value_13, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _roots.keep(_Vector([value_6, value_17], 2))
                        local_t2p_l286_8dc26dbca8_18 = _roots.bind(_Cell(value_18))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l286_8dc26dbca8_18)
                    value_21 = value_20
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0, unit_232313f05355, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c88a2e835aed, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0 = True
    with state._heap.frame(state, (local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l374_9ec5c4477e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l374_9ec5c4477e_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("prototype")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b(state, value_5, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979(state, local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1, local_t2p_l433_9754cc4ce1_2) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979, unit_48c1dcfe8c6f, unit_628c875e6a60, unit_76da72ea933b, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979 = True
    with state._heap.frame(state, (local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1, local_t2p_l433_9754cc4ce1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l432_a407c87dff_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("groupsMap")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l433_9754cc4ce1_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l434_82ee72bd7a_11 = value_11
                _roots.scopes[-1].append(local_t2p_l434_82ee72bd7a_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l434_82ee72bd7a_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("find")
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke():
                        return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9(state)
                    def clone():
                        return value_16()
                    return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_14, value_15, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                value_22 = not (value_21)
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l431_a3c7a6ae7b_0.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[8].get() if value_24._addressed & (1 << 8) else value_24._fields[8])
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("set")
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l432_a407c87dff_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l433_9754cc4ce1_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        def value_32(capture0, capture1):
                            def invoke():
                                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10(state, capture0, capture1)
                            def clone():
                                value_33 = capture0.get()
                                value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                                value_35 = _Cell(value_34)
                                value_36 = capture1.get()
                                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                                value_38 = _Cell(value_37)
                                return value_32(value_35, value_38)
                            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10), (state, capture0, capture1,))
                        value_39 = _roots.keep(value_32(value_29, value_31))
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_26, value_27, value_40)
                        _stmt_stack[-1].append(value_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
