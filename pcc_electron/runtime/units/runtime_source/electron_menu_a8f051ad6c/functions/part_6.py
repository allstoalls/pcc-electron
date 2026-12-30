# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506 = False
def fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506(state, local_t2p_l24063_ede1aa3222_0, local_t2p_l24064_c4c38073ea_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506"
    global _linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506, unit_3d0c4d3b503e, unit_6d494b0c8e2e, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506 = True
    with state._heap.frame(state, (local_t2p_l24063_ede1aa3222_0, local_t2p_l24064_c4c38073ea_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24063_ede1aa3222_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24064_c4c38073ea_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_7)
                if value_8:
                    value_10 = local_t2p_l24063_ede1aa3222_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[10].get() if value_11._addressed & (1 << 10) else value_11._fields[10])
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._copy_722c8d56560652(value_12, False)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l24064_c4c38073ea_1.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_14, value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell("checked")
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, value_20)
                    _stmt_stack[-1].append(value_21)
                    value_9 = value_21
                else:
                    value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_22)
                    value_9 = value_22
                _roots.operands[0].append(value_9)
                return value_9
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
def fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb(state, local_t2p_l24117_50019c9421_0, local_t2p_l24118_4100a9b8b1_1, local_t2p_l24119_888ae5fa3e_2, local_t2p_l24120_4afb2a42ce_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb"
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
    with state._heap.frame(state, (local_t2p_l24117_50019c9421_0, local_t2p_l24118_4100a9b8b1_1, local_t2p_l24119_888ae5fa3e_2, local_t2p_l24120_4afb2a42ce_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24120_4afb2a42ce_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7)
                if value_8:
                    value_10 = local_t2p_l24120_4afb2a42ce_3.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._copy_722c8d56560652(value_10, False)
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell("constructor")
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, value_13)
                    _stmt_stack[-1].append(value_14)
                    value_9 = value_14
                else:
                    value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                value_16 = _Cell(value_9)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l24117_50019c9421_0.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_16, value_21)
                value_23 = not (value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = _Cell("Invalid item")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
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
                value_26 = local_t2p_l24119_888ae5fa3e_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(0.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("Lt")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_28, value_31, value_32)
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l24119_888ae5fa3e_2.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_38)
                        value_40 = "Position " + value_39
                        value_41 = value_40 + " cannot be less than 0"
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_35, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_44)
                        _stmt_stack[-1].append(value_45)
                        _roots.operands[0].append(value_45)
                        return value_45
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
                value_46 = local_t2p_l24118_4100a9b8b1_1.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("getItemCount")
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke():
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846(state)
                    def clone():
                        return value_50()
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l24121_6d145bf38c_53 = value_53
                _roots.scopes[-1].append(local_t2p_l24121_6d145bf38c_53)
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
                value_55 = local_t2p_l24119_888ae5fa3e_2.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _storage._copy_722c8d56560652(value_55, False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l24121_6d145bf38c_53
                value_59 = _storage._copy_722c8d56560652(value_58, False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("Gt")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_57, value_60, value_61)
                if value_62:
                    _stmt_stack.append([])
                    try:
                        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l24119_888ae5fa3e_2.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _storage._copy_722c8d56560652(value_65, False)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_67)
                        value_69 = "Position " + value_68
                        value_70 = value_69 + " cannot be greater than the total MenuItem count"
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_64, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_73)
                        _stmt_stack[-1].append(value_74)
                        _roots.operands[0].append(value_74)
                        return value_74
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
                value_75 = local_t2p_l24120_4afb2a42ce_3.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _storage._copy_722c8d56560652(value_75, False)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("type")
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, value_78)
                _stmt_stack[-1].append(value_79)
                local_t2p_l24122_c87a267d15_79 = _roots.bind(_Cell(value_79))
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
                value_81 = local_t2p_l24122_c87a267d15_79.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _storage._copy_722c8d56560652(value_81, False)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("separator")
                _stmt_stack[-1].append(value_84)
                value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_83, value_86)
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l24118_4100a9b8b1_1.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _storage._copy_722c8d56560652(value_88, False)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("insertSeparator")
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l24119_888ae5fa3e_2.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _storage._copy_722c8d56560652(value_92, False)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        def value_95(capture0):
                            def invoke():
                                return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11(state, capture0)
                            def clone():
                                value_96 = capture0.get()
                                value_97 = _storage._copy_722c8d56560652(value_96, True)
                                value_98 = _Cell(value_97)
                                return value_95(value_98)
                            return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11), (state, capture0,))
                        value_99 = _roots.keep(value_95(value_94))
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_90, value_91, value_100)
                        _stmt_stack[-1].append(value_101)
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
                        value_102 = local_t2p_l24122_c87a267d15_79.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _storage._copy_722c8d56560652(value_102, False)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("radio")
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_104, value_107)
                        if value_108:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_109 = local_t2p_l24120_4afb2a42ce_3.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _storage._copy_722c8d56560652(value_109, False)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell("overrideReadOnlyProperty")
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l24117_50019c9421_0.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = local_t2p_l24118_4100a9b8b1_1.get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _storage._copy_722c8d56560652(value_115, False)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = local_t2p_l24119_888ae5fa3e_2.get()
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _storage._copy_722c8d56560652(value_118, False)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    def value_121(capture0, capture1, capture2):
                                        def invoke():
                                            return fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24(state, capture0, capture1, capture2)
                                        def clone():
                                            value_122 = capture0.get()
                                            value_123 = _Cell(value_122)
                                            value_124 = capture1.get()
                                            value_125 = _storage._copy_722c8d56560652(value_124, True)
                                            value_126 = _Cell(value_125)
                                            value_127 = capture2.get()
                                            value_128 = _storage._copy_722c8d56560652(value_127, True)
                                            value_129 = _Cell(value_128)
                                            return value_121(value_123, value_126, value_129)
                                        return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24), (state, capture0, capture1, capture2,))
                                    value_130 = _roots.keep(value_121(value_114, value_117, value_120))
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_111, value_112, value_131)
                                    _stmt_stack[-1].append(value_132)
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
                                    value_133 = local_t2p_l24118_4100a9b8b1_1.get()
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _storage._copy_722c8d56560652(value_133, False)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell("groupsMap")
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_135, value_136)
                                    _stmt_stack[-1].append(value_137)
                                    local_t2p_l24123_5f47050833_137 = _roots.bind(_Cell(value_137))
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
                                    value_139 = local_t2p_l24120_4afb2a42ce_3.get()
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _storage._copy_722c8d56560652(value_139, False)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell("groupId")
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_141, value_142)
                                    _stmt_stack[-1].append(value_143)
                                    local_t2p_l24124_e8b34a3a67_143 = _roots.bind(_Cell(value_143))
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
                                    value_145 = local_t2p_l24123_5f47050833_137.get()
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _storage._copy_722c8d56560652(value_145, False)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = local_t2p_l24124_e8b34a3a67_143.get()
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _storage._copy_722c8d56560652(value_148, False)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_147, value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_152)
                                    if value_153:
                                        def value_154():
                                            with _roots.heap.statement_context:
                                                value_155 = local_t2p_l24123_5f47050833_137.get()
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = _storage._copy_722c8d56560652(value_155, False)
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = _Cell(value_156)
                                                _stmt_stack[-1].append(value_157)
                                                value_158 = local_t2p_l24124_e8b34a3a67_143.get()
                                                _stmt_stack[-1].append(value_158)
                                                value_159 = _storage._copy_722c8d56560652(value_158, False)
                                                _stmt_stack[-1].append(value_159)
                                                value_160 = _Cell(value_159)
                                                _stmt_stack[-1].append(value_160)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_161 = _Vector([], 0)
                                                        local_t2p_l24125_f6f875dd5b_161 = _roots.bind(_Cell(value_161))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_163 = _roots.keep(local_t2p_l24125_f6f875dd5b_161)
                                                    value_164 = value_163
                                                value_165 = _Cell(value_164)
                                                _stmt_stack[-1].append(value_165)
                                                value_166 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_165)
                                                _stmt_stack[-1].append(value_166)
                                                value_167 = _Cell(value_166)
                                                _stmt_stack[-1].append(value_167)
                                                value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1(state, value_157, value_160, value_167)
                                        value_154()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_169 = local_t2p_l24118_4100a9b8b1_1.get()
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _storage._copy_722c8d56560652(value_169, False)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell("groupsMap")
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_171, value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell(value_173)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = local_t2p_l24120_4afb2a42ce_3.get()
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = _storage._copy_722c8d56560652(value_175, False)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell("groupId")
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_177, value_178)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_174, value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell(value_181)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell("push")
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = local_t2p_l24120_4afb2a42ce_3.get()
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _storage._copy_722c8d56560652(value_184, False)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    def value_187(capture0):
                                        def invoke():
                                            return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7(state, capture0)
                                        def clone():
                                            value_188 = capture0.get()
                                            value_189 = _storage._copy_722c8d56560652(value_188, True)
                                            value_190 = _Cell(value_189)
                                            return value_187(value_190)
                                        return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7), (state, capture0,))
                                    value_191 = _roots.keep(value_187(value_186))
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_182, value_183, value_192)
                                    _stmt_stack[-1].append(value_193)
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
                                    value_194 = local_t2p_l24117_50019c9421_0.get()
                                    _stmt_stack[-1].append(value_194)
                                    if value_194 is None:
                                        raise PortableFault(1, None)
                                    value_195 = value_194.get()
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = (value_195._fields[8].get() if value_195._addressed & (1 << 8) else value_195._fields[8])
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _storage._copy_722c8d56560652(value_196, False)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell("set")
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = local_t2p_l24120_4afb2a42ce_3.get()
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _storage._copy_722c8d56560652(value_200, False)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    def value_203(capture0):
                                        def invoke():
                                            return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be(state, capture0)
                                        def clone():
                                            value_204 = capture0.get()
                                            value_205 = _storage._copy_722c8d56560652(value_204, True)
                                            value_206 = _Cell(value_205)
                                            return value_203(value_206)
                                        return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be), (state, capture0,))
                                    value_207 = _roots.keep(value_203(value_202))
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_198, value_199, value_208)
                                    _stmt_stack[-1].append(value_209)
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
                                    value_210 = local_t2p_l24120_4afb2a42ce_3.get()
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _storage._copy_722c8d56560652(value_210, False)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = _Cell("checked")
                                    _stmt_stack[-1].append(value_213)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_214 = _Cell("enumerable")
                                            value_215 = _Cell("get")
                                            value_216 = _Cell("set")
                                            value_217 = _Vector([value_214, value_215, value_216], 3)
                                            local_t2p_l24126_70e6c8b1e6_217 = _roots.bind(_Cell(value_217))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_219 = _roots.keep(local_t2p_l24126_70e6c8b1e6_217)
                                        value_220 = value_219
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_222 = _Cell(True)
                                            _stmt_stack[-1].append(value_222)
                                            value_223 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_222)
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = _Cell(value_223)
                                            _stmt_stack[-1].append(value_224)
                                            value_225 = _Cell("get")
                                            _stmt_stack[-1].append(value_225)
                                            value_226 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_226)
                                            value_227 = _Cell("()=>c.get(e)")
                                            _stmt_stack[-1].append(value_227)
                                            value_228 = local_t2p_l24117_50019c9421_0.get()
                                            _stmt_stack[-1].append(value_228)
                                            value_229 = _Cell(value_228)
                                            _stmt_stack[-1].append(value_229)
                                            value_230 = local_t2p_l24120_4afb2a42ce_3.get()
                                            _stmt_stack[-1].append(value_230)
                                            value_231 = _storage._copy_722c8d56560652(value_230, False)
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = _Cell(value_231)
                                            _stmt_stack[-1].append(value_232)
                                            def value_233(capture0, capture1):
                                                def invoke(argument2, argument3):
                                                    return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    value_234 = capture0.get()
                                                    value_235 = _Cell(value_234)
                                                    value_236 = capture1.get()
                                                    value_237 = _storage._copy_722c8d56560652(value_236, True)
                                                    value_238 = _Cell(value_237)
                                                    return value_233(value_235, value_238)
                                                return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76), (state, capture0, capture1,))
                                            value_239 = _roots.keep(value_233(value_229, value_232))
                                            value_240 = _Cell(value_239)
                                            _stmt_stack[-1].append(value_240)
                                            value_241 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_225, value_226, value_227, value_240)
                                            _stmt_stack[-1].append(value_241)
                                            value_242 = _Cell(value_241)
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = _Cell("set")
                                            _stmt_stack[-1].append(value_243)
                                            value_244 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_244)
                                            value_245 = _Cell("()=>{for(const t of this.groupsMap[e.groupId])t!==e&&c.set(t,!1);c.set(e,!0)}")
                                            _stmt_stack[-1].append(value_245)
                                            value_246 = local_t2p_l24117_50019c9421_0.get()
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = _Cell(value_246)
                                            _stmt_stack[-1].append(value_247)
                                            value_248 = local_t2p_l24118_4100a9b8b1_1.get()
                                            _stmt_stack[-1].append(value_248)
                                            value_249 = _storage._copy_722c8d56560652(value_248, False)
                                            _stmt_stack[-1].append(value_249)
                                            value_250 = _Cell(value_249)
                                            _stmt_stack[-1].append(value_250)
                                            value_251 = local_t2p_l24120_4afb2a42ce_3.get()
                                            _stmt_stack[-1].append(value_251)
                                            value_252 = _storage._copy_722c8d56560652(value_251, False)
                                            _stmt_stack[-1].append(value_252)
                                            value_253 = _Cell(value_252)
                                            _stmt_stack[-1].append(value_253)
                                            def value_254(capture0, capture1, capture2):
                                                def invoke(argument3, argument4):
                                                    return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_255 = capture0.get()
                                                    value_256 = _Cell(value_255)
                                                    value_257 = capture1.get()
                                                    value_258 = _storage._copy_722c8d56560652(value_257, True)
                                                    value_259 = _Cell(value_258)
                                                    value_260 = capture2.get()
                                                    value_261 = _storage._copy_722c8d56560652(value_260, True)
                                                    value_262 = _Cell(value_261)
                                                    return value_254(value_256, value_259, value_262)
                                                return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a), (state, capture0, capture1, capture2,))
                                            value_263 = _roots.keep(value_254(value_247, value_250, value_253))
                                            value_264 = _Cell(value_263)
                                            _stmt_stack[-1].append(value_264)
                                            value_265 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_243, value_244, value_245, value_264)
                                            _stmt_stack[-1].append(value_265)
                                            value_266 = _Cell(value_265)
                                            _stmt_stack[-1].append(value_266)
                                            value_267 = _roots.keep(_Vector([value_224, value_242, value_266], 3))
                                            local_t2p_l24127_45392673c5_267 = _roots.bind(_Cell(value_267))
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
                                        value_269 = _roots.keep(local_t2p_l24127_45392673c5_267)
                                        value_270 = value_269
                                    value_271 = _Cell(value_270)
                                    _stmt_stack[-1].append(value_271)
                                    value_272 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_221, value_271)
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = _Cell(value_272)
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_212, value_213, value_273)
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
                                    value_275 = local_t2p_l24118_4100a9b8b1_1.get()
                                    _stmt_stack[-1].append(value_275)
                                    value_276 = _storage._copy_722c8d56560652(value_275, False)
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = _Cell(value_276)
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = _Cell("insertRadioItem")
                                    _stmt_stack[-1].append(value_278)
                                    value_279 = local_t2p_l24119_888ae5fa3e_2.get()
                                    _stmt_stack[-1].append(value_279)
                                    value_280 = _storage._copy_722c8d56560652(value_279, False)
                                    _stmt_stack[-1].append(value_280)
                                    value_281 = _Cell(value_280)
                                    _stmt_stack[-1].append(value_281)
                                    value_282 = local_t2p_l24120_4afb2a42ce_3.get()
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = _storage._copy_722c8d56560652(value_282, False)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = _Cell(value_283)
                                    _stmt_stack[-1].append(value_284)
                                    def value_285(capture0, capture1):
                                        def invoke():
                                            return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded(state, capture0, capture1)
                                        def clone():
                                            value_286 = capture0.get()
                                            value_287 = _storage._copy_722c8d56560652(value_286, True)
                                            value_288 = _Cell(value_287)
                                            value_289 = capture1.get()
                                            value_290 = _storage._copy_722c8d56560652(value_289, True)
                                            value_291 = _Cell(value_290)
                                            return value_285(value_288, value_291)
                                        return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded), (state, capture0, capture1,))
                                    value_292 = _roots.keep(value_285(value_281, value_284))
                                    value_293 = _Cell(value_292)
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_277, value_278, value_293)
                                    _stmt_stack[-1].append(value_294)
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
                                value_295 = local_t2p_l24122_c87a267d15_79.get()
                                _stmt_stack[-1].append(value_295)
                                value_296 = _storage._copy_722c8d56560652(value_295, False)
                                _stmt_stack[-1].append(value_296)
                                value_297 = _Cell(value_296)
                                _stmt_stack[-1].append(value_297)
                                value_298 = _Cell("submenu")
                                _stmt_stack[-1].append(value_298)
                                value_299 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_298)
                                _stmt_stack[-1].append(value_299)
                                value_300 = _Cell(value_299)
                                _stmt_stack[-1].append(value_300)
                                value_301 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_297, value_300)
                                value_302 = value_301
                                if not value_301:
                                    value_303 = local_t2p_l24122_c87a267d15_79.get()
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = _storage._copy_722c8d56560652(value_303, False)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = _Cell("palette")
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _Cell(value_307)
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_305, value_308)
                                    value_302 = value_309
                                if value_302:
                                    _stmt_stack.append([])
                                    try:
                                        value_310 = local_t2p_l24118_4100a9b8b1_1.get()
                                        _stmt_stack[-1].append(value_310)
                                        value_311 = _storage._copy_722c8d56560652(value_310, False)
                                        _stmt_stack[-1].append(value_311)
                                        value_312 = _Cell(value_311)
                                        _stmt_stack[-1].append(value_312)
                                        value_313 = _Cell("insertSubMenu")
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = local_t2p_l24119_888ae5fa3e_2.get()
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = _storage._copy_722c8d56560652(value_314, False)
                                        _stmt_stack[-1].append(value_315)
                                        value_316 = _Cell(value_315)
                                        _stmt_stack[-1].append(value_316)
                                        value_317 = local_t2p_l24120_4afb2a42ce_3.get()
                                        _stmt_stack[-1].append(value_317)
                                        value_318 = _storage._copy_722c8d56560652(value_317, False)
                                        _stmt_stack[-1].append(value_318)
                                        value_319 = _Cell(value_318)
                                        _stmt_stack[-1].append(value_319)
                                        def value_320(capture0, capture1):
                                            def invoke():
                                                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4(state, capture0, capture1)
                                            def clone():
                                                value_321 = capture0.get()
                                                value_322 = _storage._copy_722c8d56560652(value_321, True)
                                                value_323 = _Cell(value_322)
                                                value_324 = capture1.get()
                                                value_325 = _storage._copy_722c8d56560652(value_324, True)
                                                value_326 = _Cell(value_325)
                                                return value_320(value_323, value_326)
                                            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4), (state, capture0, capture1,))
                                        value_327 = _roots.keep(value_320(value_316, value_319))
                                        value_328 = _Cell(value_327)
                                        _stmt_stack[-1].append(value_328)
                                        value_329 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_312, value_313, value_328)
                                        _stmt_stack[-1].append(value_329)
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
                                        value_330 = local_t2p_l24122_c87a267d15_79.get()
                                        _stmt_stack[-1].append(value_330)
                                        value_331 = _storage._copy_722c8d56560652(value_330, False)
                                        _stmt_stack[-1].append(value_331)
                                        value_332 = _Cell(value_331)
                                        _stmt_stack[-1].append(value_332)
                                        value_333 = _Cell("checkbox")
                                        _stmt_stack[-1].append(value_333)
                                        value_334 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_333)
                                        _stmt_stack[-1].append(value_334)
                                        value_335 = _Cell(value_334)
                                        _stmt_stack[-1].append(value_335)
                                        value_336 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_332, value_335)
                                        if value_336:
                                            def value_337():
                                                with _roots.heap.statement_context:
                                                    value_338 = local_t2p_l24118_4100a9b8b1_1.get()
                                                    _stmt_stack[-1].append(value_338)
                                                    value_339 = _storage._copy_722c8d56560652(value_338, False)
                                                    _stmt_stack[-1].append(value_339)
                                                    value_340 = _Cell(value_339)
                                                    _stmt_stack[-1].append(value_340)
                                                    value_341 = _Cell("insertCheckItem")
                                                    _stmt_stack[-1].append(value_341)
                                                    value_342 = local_t2p_l24119_888ae5fa3e_2.get()
                                                    _stmt_stack[-1].append(value_342)
                                                    value_343 = _storage._copy_722c8d56560652(value_342, False)
                                                    _stmt_stack[-1].append(value_343)
                                                    value_344 = _Cell(value_343)
                                                    _stmt_stack[-1].append(value_344)
                                                    value_345 = local_t2p_l24120_4afb2a42ce_3.get()
                                                    _stmt_stack[-1].append(value_345)
                                                    value_346 = _storage._copy_722c8d56560652(value_345, False)
                                                    _stmt_stack[-1].append(value_346)
                                                    value_347 = _Cell(value_346)
                                                    _stmt_stack[-1].append(value_347)
                                                    def value_348(capture0, capture1):
                                                        def invoke():
                                                            return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256(state, capture0, capture1)
                                                        def clone():
                                                            value_349 = capture0.get()
                                                            value_350 = _storage._copy_722c8d56560652(value_349, True)
                                                            value_351 = _Cell(value_350)
                                                            value_352 = capture1.get()
                                                            value_353 = _storage._copy_722c8d56560652(value_352, True)
                                                            value_354 = _Cell(value_353)
                                                            return value_348(value_351, value_354)
                                                        return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256), (state, capture0, capture1,))
                                                    value_355 = _roots.keep(value_348(value_344, value_347))
                                                    value_356 = _Cell(value_355)
                                                    _stmt_stack[-1].append(value_356)
                                                    value_357 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_340, value_341, value_356)
                                                    _stmt_stack[-1].append(value_357)
                                            value_337()
                                        else:
                                            def value_358():
                                                with _roots.heap.statement_context:
                                                    value_359 = local_t2p_l24122_c87a267d15_79.get()
                                                    _stmt_stack[-1].append(value_359)
                                                    value_360 = _storage._copy_722c8d56560652(value_359, False)
                                                    _stmt_stack[-1].append(value_360)
                                                    value_361 = _Cell(value_360)
                                                    _stmt_stack[-1].append(value_361)
                                                    value_362 = _Cell("normal")
                                                    _stmt_stack[-1].append(value_362)
                                                    value_363 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_362)
                                                    _stmt_stack[-1].append(value_363)
                                                    value_364 = _Cell(value_363)
                                                    _stmt_stack[-1].append(value_364)
                                                    value_365 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_361, value_364)
                                                    value_366 = value_365
                                                    if not value_365:
                                                        value_367 = local_t2p_l24122_c87a267d15_79.get()
                                                        _stmt_stack[-1].append(value_367)
                                                        value_368 = _storage._copy_722c8d56560652(value_367, False)
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = _Cell(value_368)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = _Cell("header")
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_370)
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = _Cell(value_371)
                                                        _stmt_stack[-1].append(value_372)
                                                        value_373 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_369, value_372)
                                                        value_366 = value_373
                                                    if value_366:
                                                        with _roots.heap.statement_context:
                                                            value_374 = local_t2p_l24118_4100a9b8b1_1.get()
                                                            _stmt_stack[-1].append(value_374)
                                                            value_375 = _storage._copy_722c8d56560652(value_374, False)
                                                            _stmt_stack[-1].append(value_375)
                                                            value_376 = _Cell(value_375)
                                                            _stmt_stack[-1].append(value_376)
                                                            value_377 = _Cell("insertItem")
                                                            _stmt_stack[-1].append(value_377)
                                                            value_378 = local_t2p_l24119_888ae5fa3e_2.get()
                                                            _stmt_stack[-1].append(value_378)
                                                            value_379 = _storage._copy_722c8d56560652(value_378, False)
                                                            _stmt_stack[-1].append(value_379)
                                                            value_380 = _Cell(value_379)
                                                            _stmt_stack[-1].append(value_380)
                                                            value_381 = local_t2p_l24120_4afb2a42ce_3.get()
                                                            _stmt_stack[-1].append(value_381)
                                                            value_382 = _storage._copy_722c8d56560652(value_381, False)
                                                            _stmt_stack[-1].append(value_382)
                                                            value_383 = _Cell(value_382)
                                                            _stmt_stack[-1].append(value_383)
                                                            def value_384(capture0, capture1):
                                                                def invoke():
                                                                    return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d(state, capture0, capture1)
                                                                def clone():
                                                                    value_385 = capture0.get()
                                                                    value_386 = _storage._copy_722c8d56560652(value_385, True)
                                                                    value_387 = _Cell(value_386)
                                                                    value_388 = capture1.get()
                                                                    value_389 = _storage._copy_722c8d56560652(value_388, True)
                                                                    value_390 = _Cell(value_389)
                                                                    return value_384(value_387, value_390)
                                                                return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d), (state, capture0, capture1,))
                                                            value_391 = _roots.keep(value_384(value_380, value_383))
                                                            value_392 = _Cell(value_391)
                                                            _stmt_stack[-1].append(value_392)
                                                            value_393 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_376, value_377, value_392)
                                                            _stmt_stack[-1].append(value_393)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_394 = _Cell("t2p: Electron Menu insert requires an admitted item type")
                                                            _stmt_stack[-1].append(value_394)
                                                            value_395 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_394)
                                                            _stmt_stack[-1].append(value_395)
                                                            raise _Return(value_395)
                                            value_358()
            _stmt_stack.append([])
            try:
                value_396 = local_t2p_l24120_4afb2a42ce_3.get()
                _stmt_stack[-1].append(value_396)
                value_397 = _storage._copy_722c8d56560652(value_396, False)
                _stmt_stack[-1].append(value_397)
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_399)
                value_400 = local_t2p_l24118_4100a9b8b1_1.get()
                _stmt_stack[-1].append(value_400)
                value_401 = _storage._copy_722c8d56560652(value_400, False)
                _stmt_stack[-1].append(value_401)
                value_402 = _Cell(value_401)
                _stmt_stack[-1].append(value_402)
                def value_403(capture0):
                    def invoke():
                        return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955(state, capture0)
                    def clone():
                        value_404 = capture0.get()
                        value_405 = _storage._copy_722c8d56560652(value_404, True)
                        value_406 = _Cell(value_405)
                        return value_403(value_406)
                    return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955), (state, capture0,))
                value_407 = _roots.keep(value_403(value_402))
                value_408 = _Cell(value_407)
                _stmt_stack[-1].append(value_408)
                value_409 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_398, value_399, value_408)
                _stmt_stack[-1].append(value_409)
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
                value_410 = local_t2p_l24118_4100a9b8b1_1.get()
                _stmt_stack[-1].append(value_410)
                value_411 = _storage._copy_722c8d56560652(value_410, False)
                _stmt_stack[-1].append(value_411)
                value_412 = _Cell(value_411)
                _stmt_stack[-1].append(value_412)
                value_413 = _Cell("items")
                _stmt_stack[-1].append(value_413)
                value_414 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_412, value_413)
                _stmt_stack[-1].append(value_414)
                value_415 = _Cell(value_414)
                _stmt_stack[-1].append(value_415)
                value_416 = _Cell("splice")
                _stmt_stack[-1].append(value_416)
                value_417 = local_t2p_l24119_888ae5fa3e_2.get()
                _stmt_stack[-1].append(value_417)
                value_418 = _storage._copy_722c8d56560652(value_417, False)
                _stmt_stack[-1].append(value_418)
                value_419 = _Cell(value_418)
                _stmt_stack[-1].append(value_419)
                value_420 = local_t2p_l24120_4afb2a42ce_3.get()
                _stmt_stack[-1].append(value_420)
                value_421 = _storage._copy_722c8d56560652(value_420, False)
                _stmt_stack[-1].append(value_421)
                value_422 = _Cell(value_421)
                _stmt_stack[-1].append(value_422)
                def value_423(capture0, capture1):
                    def invoke():
                        return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5(state, capture0, capture1)
                    def clone():
                        value_424 = capture0.get()
                        value_425 = _storage._copy_722c8d56560652(value_424, True)
                        value_426 = _Cell(value_425)
                        value_427 = capture1.get()
                        value_428 = _storage._copy_722c8d56560652(value_427, True)
                        value_429 = _Cell(value_428)
                        return value_423(value_426, value_429)
                    return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5), (state, capture0, capture1,))
                value_430 = _roots.keep(value_423(value_419, value_422))
                value_431 = _Cell(value_430)
                _stmt_stack[-1].append(value_431)
                value_432 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_415, value_416, value_431)
                _stmt_stack[-1].append(value_432)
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
                value_433 = local_t2p_l24118_4100a9b8b1_1.get()
                _stmt_stack[-1].append(value_433)
                value_434 = _storage._copy_722c8d56560652(value_433, False)
                _stmt_stack[-1].append(value_434)
                value_435 = _Cell(value_434)
                _stmt_stack[-1].append(value_435)
                value_436 = _Cell("commandsMap")
                _stmt_stack[-1].append(value_436)
                value_437 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_435, value_436)
                _stmt_stack[-1].append(value_437)
                value_438 = _Cell(value_437)
                _stmt_stack[-1].append(value_438)
                value_439 = local_t2p_l24120_4afb2a42ce_3.get()
                _stmt_stack[-1].append(value_439)
                value_440 = _storage._copy_722c8d56560652(value_439, False)
                _stmt_stack[-1].append(value_440)
                value_441 = _Cell(value_440)
                _stmt_stack[-1].append(value_441)
                value_442 = _Cell("commandId")
                _stmt_stack[-1].append(value_442)
                value_443 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_441, value_442)
                _stmt_stack[-1].append(value_443)
                value_444 = _Cell(value_443)
                _stmt_stack[-1].append(value_444)
                value_445 = local_t2p_l24120_4afb2a42ce_3.get()
                _stmt_stack[-1].append(value_445)
                value_446 = _storage._copy_722c8d56560652(value_445, False)
                _stmt_stack[-1].append(value_446)
                value_447 = _Cell(value_446)
                _stmt_stack[-1].append(value_447)
                value_448 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1(state, value_438, value_444, value_447)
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
                value_449 = local_t2p_l24120_4afb2a42ce_3.get()
                _stmt_stack[-1].append(value_449)
                value_450 = _storage._copy_722c8d56560652(value_449, False)
                _stmt_stack[-1].append(value_450)
                value_451 = _Cell(value_450)
                _stmt_stack[-1].append(value_451)
                value_452 = _Cell("toolTip")
                _stmt_stack[-1].append(value_452)
                value_453 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_451, value_452)
                _stmt_stack[-1].append(value_453)
                value_454 = _Cell(value_453)
                _stmt_stack[-1].append(value_454)
                value_455 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_454)
                if value_455:
                    _stmt_stack.append([])
                    try:
                        value_456 = local_t2p_l24118_4100a9b8b1_1.get()
                        _stmt_stack[-1].append(value_456)
                        value_457 = _storage._copy_722c8d56560652(value_456, False)
                        _stmt_stack[-1].append(value_457)
                        value_458 = _Cell(value_457)
                        _stmt_stack[-1].append(value_458)
                        value_459 = _Cell("setToolTip")
                        _stmt_stack[-1].append(value_459)
                        value_460 = local_t2p_l24119_888ae5fa3e_2.get()
                        _stmt_stack[-1].append(value_460)
                        value_461 = _storage._copy_722c8d56560652(value_460, False)
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell(value_461)
                        _stmt_stack[-1].append(value_462)
                        value_463 = local_t2p_l24120_4afb2a42ce_3.get()
                        _stmt_stack[-1].append(value_463)
                        value_464 = _storage._copy_722c8d56560652(value_463, False)
                        _stmt_stack[-1].append(value_464)
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        def value_466(capture0, capture1):
                            def invoke():
                                return unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f(state, capture0, capture1)
                            def clone():
                                value_467 = capture0.get()
                                value_468 = _storage._copy_722c8d56560652(value_467, True)
                                value_469 = _Cell(value_468)
                                value_470 = capture1.get()
                                value_471 = _storage._copy_722c8d56560652(value_470, True)
                                value_472 = _Cell(value_471)
                                return value_466(value_469, value_472)
                            return _Function(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f, invoke, clone, state._function_code(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f), (state, capture0, capture1,))
                        value_473 = _roots.keep(value_466(value_462, value_465))
                        value_474 = _Cell(value_473)
                        _stmt_stack[-1].append(value_474)
                        value_475 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_458, value_459, value_474)
                        _stmt_stack[-1].append(value_475)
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
                value_476 = local_t2p_l24120_4afb2a42ce_3.get()
                _stmt_stack[-1].append(value_476)
                value_477 = _storage._copy_722c8d56560652(value_476, False)
                _stmt_stack[-1].append(value_477)
                value_478 = _Cell(value_477)
                _stmt_stack[-1].append(value_478)
                value_479 = _Cell("icon")
                _stmt_stack[-1].append(value_479)
                value_480 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_478, value_479)
                _stmt_stack[-1].append(value_480)
                value_481 = _Cell(value_480)
                _stmt_stack[-1].append(value_481)
                value_482 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_481)
                if value_482:
                    _stmt_stack.append([])
                    try:
                        value_483 = local_t2p_l24118_4100a9b8b1_1.get()
                        _stmt_stack[-1].append(value_483)
                        value_484 = _storage._copy_722c8d56560652(value_483, False)
                        _stmt_stack[-1].append(value_484)
                        value_485 = _Cell(value_484)
                        _stmt_stack[-1].append(value_485)
                        value_486 = _Cell("setIcon")
                        _stmt_stack[-1].append(value_486)
                        value_487 = local_t2p_l24119_888ae5fa3e_2.get()
                        _stmt_stack[-1].append(value_487)
                        value_488 = _storage._copy_722c8d56560652(value_487, False)
                        _stmt_stack[-1].append(value_488)
                        value_489 = _Cell(value_488)
                        _stmt_stack[-1].append(value_489)
                        value_490 = local_t2p_l24120_4afb2a42ce_3.get()
                        _stmt_stack[-1].append(value_490)
                        value_491 = _storage._copy_722c8d56560652(value_490, False)
                        _stmt_stack[-1].append(value_491)
                        value_492 = _Cell(value_491)
                        _stmt_stack[-1].append(value_492)
                        def value_493(capture0, capture1):
                            def invoke():
                                return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77(state, capture0, capture1)
                            def clone():
                                value_494 = capture0.get()
                                value_495 = _storage._copy_722c8d56560652(value_494, True)
                                value_496 = _Cell(value_495)
                                value_497 = capture1.get()
                                value_498 = _storage._copy_722c8d56560652(value_497, True)
                                value_499 = _Cell(value_498)
                                return value_493(value_496, value_499)
                            return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77), (state, capture0, capture1,))
                        value_500 = _roots.keep(value_493(value_489, value_492))
                        value_501 = _Cell(value_500)
                        _stmt_stack[-1].append(value_501)
                        value_502 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_485, value_486, value_501)
                        _stmt_stack[-1].append(value_502)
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
                value_503 = local_t2p_l24120_4afb2a42ce_3.get()
                _stmt_stack[-1].append(value_503)
                value_504 = _storage._copy_722c8d56560652(value_503, False)
                _stmt_stack[-1].append(value_504)
                value_505 = _Cell(value_504)
                _stmt_stack[-1].append(value_505)
                value_506 = _Cell("role")
                _stmt_stack[-1].append(value_506)
                value_507 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_505, value_506)
                _stmt_stack[-1].append(value_507)
                value_508 = _Cell(value_507)
                _stmt_stack[-1].append(value_508)
                value_509 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_508)
                if value_509:
                    _stmt_stack.append([])
                    try:
                        value_510 = local_t2p_l24118_4100a9b8b1_1.get()
                        _stmt_stack[-1].append(value_510)
                        value_511 = _storage._copy_722c8d56560652(value_510, False)
                        _stmt_stack[-1].append(value_511)
                        value_512 = _Cell(value_511)
                        _stmt_stack[-1].append(value_512)
                        value_513 = _Cell("setRole")
                        _stmt_stack[-1].append(value_513)
                        value_514 = local_t2p_l24119_888ae5fa3e_2.get()
                        _stmt_stack[-1].append(value_514)
                        value_515 = _storage._copy_722c8d56560652(value_514, False)
                        _stmt_stack[-1].append(value_515)
                        value_516 = _Cell(value_515)
                        _stmt_stack[-1].append(value_516)
                        value_517 = local_t2p_l24120_4afb2a42ce_3.get()
                        _stmt_stack[-1].append(value_517)
                        value_518 = _storage._copy_722c8d56560652(value_517, False)
                        _stmt_stack[-1].append(value_518)
                        value_519 = _Cell(value_518)
                        _stmt_stack[-1].append(value_519)
                        def value_520(capture0, capture1):
                            def invoke():
                                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203(state, capture0, capture1)
                            def clone():
                                value_521 = capture0.get()
                                value_522 = _storage._copy_722c8d56560652(value_521, True)
                                value_523 = _Cell(value_522)
                                value_524 = capture1.get()
                                value_525 = _storage._copy_722c8d56560652(value_524, True)
                                value_526 = _Cell(value_525)
                                return value_520(value_523, value_526)
                            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203), (state, capture0, capture1,))
                        value_527 = _roots.keep(value_520(value_516, value_519))
                        value_528 = _Cell(value_527)
                        _stmt_stack[-1].append(value_528)
                        value_529 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_512, value_513, value_528)
                        _stmt_stack[-1].append(value_529)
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
                value_530 = local_t2p_l24120_4afb2a42ce_3.get()
                _stmt_stack[-1].append(value_530)
                value_531 = _storage._copy_722c8d56560652(value_530, False)
                _stmt_stack[-1].append(value_531)
                value_532 = _Cell(value_531)
                _stmt_stack[-1].append(value_532)
                value_533 = _Cell("type")
                _stmt_stack[-1].append(value_533)
                value_534 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_532, value_533)
                _stmt_stack[-1].append(value_534)
                value_535 = _Cell(value_534)
                _stmt_stack[-1].append(value_535)
                value_536 = _Cell("palette")
                _stmt_stack[-1].append(value_536)
                value_537 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_536)
                _stmt_stack[-1].append(value_537)
                value_538 = _Cell(value_537)
                _stmt_stack[-1].append(value_538)
                value_539 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_535, value_538)
                value_540 = value_539
                if not value_539:
                    value_541 = local_t2p_l24120_4afb2a42ce_3.get()
                    _stmt_stack[-1].append(value_541)
                    value_542 = _storage._copy_722c8d56560652(value_541, False)
                    _stmt_stack[-1].append(value_542)
                    value_543 = _Cell(value_542)
                    _stmt_stack[-1].append(value_543)
                    value_544 = _Cell("type")
                    _stmt_stack[-1].append(value_544)
                    value_545 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_543, value_544)
                    _stmt_stack[-1].append(value_545)
                    value_546 = _Cell(value_545)
                    _stmt_stack[-1].append(value_546)
                    value_547 = _Cell("header")
                    _stmt_stack[-1].append(value_547)
                    value_548 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_547)
                    _stmt_stack[-1].append(value_548)
                    value_549 = _Cell(value_548)
                    _stmt_stack[-1].append(value_549)
                    value_550 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_546, value_549)
                    value_540 = value_550
                if value_540:
                    _stmt_stack.append([])
                    try:
                        value_551 = local_t2p_l24118_4100a9b8b1_1.get()
                        _stmt_stack[-1].append(value_551)
                        value_552 = _storage._copy_722c8d56560652(value_551, False)
                        _stmt_stack[-1].append(value_552)
                        value_553 = _Cell(value_552)
                        _stmt_stack[-1].append(value_553)
                        value_554 = _Cell("setCustomType")
                        _stmt_stack[-1].append(value_554)
                        value_555 = local_t2p_l24119_888ae5fa3e_2.get()
                        _stmt_stack[-1].append(value_555)
                        value_556 = _storage._copy_722c8d56560652(value_555, False)
                        _stmt_stack[-1].append(value_556)
                        value_557 = _Cell(value_556)
                        _stmt_stack[-1].append(value_557)
                        value_558 = local_t2p_l24120_4afb2a42ce_3.get()
                        _stmt_stack[-1].append(value_558)
                        value_559 = _storage._copy_722c8d56560652(value_558, False)
                        _stmt_stack[-1].append(value_559)
                        value_560 = _Cell(value_559)
                        _stmt_stack[-1].append(value_560)
                        def value_561(capture0, capture1):
                            def invoke():
                                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3(state, capture0, capture1)
                            def clone():
                                value_562 = capture0.get()
                                value_563 = _storage._copy_722c8d56560652(value_562, True)
                                value_564 = _Cell(value_563)
                                value_565 = capture1.get()
                                value_566 = _storage._copy_722c8d56560652(value_565, True)
                                value_567 = _Cell(value_566)
                                return value_561(value_564, value_567)
                            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3), (state, capture0, capture1,))
                        value_568 = _roots.keep(value_561(value_557, value_560))
                        value_569 = _Cell(value_568)
                        _stmt_stack[-1].append(value_569)
                        value_570 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_553, value_554, value_569)
                        _stmt_stack[-1].append(value_570)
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
                value_571 = local_t2p_l24120_4afb2a42ce_3.get()
                _stmt_stack[-1].append(value_571)
                value_572 = _storage._copy_722c8d56560652(value_571, False)
                _stmt_stack[-1].append(value_572)
                value_573 = _Cell(value_572)
                _stmt_stack[-1].append(value_573)
                value_574 = _Cell("badge")
                _stmt_stack[-1].append(value_574)
                value_575 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_573, value_574)
                _stmt_stack[-1].append(value_575)
                value_576 = _Cell(value_575)
                _stmt_stack[-1].append(value_576)
                value_577 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_576)
                if value_577:
                    _stmt_stack.append([])
                    try:
                        value_578 = local_t2p_l24118_4100a9b8b1_1.get()
                        _stmt_stack[-1].append(value_578)
                        value_579 = _storage._copy_722c8d56560652(value_578, False)
                        _stmt_stack[-1].append(value_579)
                        value_580 = _Cell(value_579)
                        _stmt_stack[-1].append(value_580)
                        value_581 = _Cell("setBadge")
                        _stmt_stack[-1].append(value_581)
                        value_582 = local_t2p_l24119_888ae5fa3e_2.get()
                        _stmt_stack[-1].append(value_582)
                        value_583 = _storage._copy_722c8d56560652(value_582, False)
                        _stmt_stack[-1].append(value_583)
                        value_584 = _Cell(value_583)
                        _stmt_stack[-1].append(value_584)
                        value_585 = local_t2p_l24120_4afb2a42ce_3.get()
                        _stmt_stack[-1].append(value_585)
                        value_586 = _storage._copy_722c8d56560652(value_585, False)
                        _stmt_stack[-1].append(value_586)
                        value_587 = _Cell(value_586)
                        _stmt_stack[-1].append(value_587)
                        def value_588(capture0, capture1):
                            def invoke():
                                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a(state, capture0, capture1)
                            def clone():
                                value_589 = capture0.get()
                                value_590 = _storage._copy_722c8d56560652(value_589, True)
                                value_591 = _Cell(value_590)
                                value_592 = capture1.get()
                                value_593 = _storage._copy_722c8d56560652(value_592, True)
                                value_594 = _Cell(value_593)
                                return value_588(value_591, value_594)
                            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a), (state, capture0, capture1,))
                        value_595 = _roots.keep(value_588(value_584, value_587))
                        value_596 = _Cell(value_595)
                        _stmt_stack[-1].append(value_596)
                        value_597 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_580, value_581, value_596)
                        _stmt_stack[-1].append(value_597)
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
                value_598 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_598)
                _roots.operands[0].append(value_598)
                return value_598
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
                        local_t2p_l24257_6a60227d09_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l24257_6a60227d09_1)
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4(state, local_t2p_l24286_309570d7ba_0, local_t2p_l24287_ad6489546f_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4, unit_94fcf8ebe408, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4 = True
    with state._heap.frame(state, (local_t2p_l24286_309570d7ba_0, local_t2p_l24287_ad6489546f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l24287_ad6489546f_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l24286_309570d7ba_0.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_9)
                        if value_10:
                            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                            _stmt_stack[-1].append(value_12)
                            value_11 = value_12
                        else:
                            value_13 = local_t2p_l24286_309570d7ba_0.get()
                            _stmt_stack[-1].append(value_13)
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _storage._copy_722c8d56560652(value_14, False)
                            _stmt_stack[-1].append(value_15)
                            value_11 = value_15
                        value_16 = _Cell(value_11)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _roots.keep(_Vector([value_5, value_16], 2))
                        local_t2p_l24288_39546a6f2e_17 = _roots.bind(_Cell(value_17))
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
                    value_19 = _roots.keep(local_t2p_l24288_39546a6f2e_17)
                    value_20 = value_19
                _roots.operands[0].append(value_20)
                return value_20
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18(state, local_t2p_l24297_c36df96da7_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18 = True
    with state._heap.frame(state, (local_t2p_l24297_c36df96da7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l24297_c36df96da7_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l24297_c36df96da7_0.get()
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
                        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l24297_c36df96da7_0.get()
                        _stmt_stack[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_13, value_19], 2))
                        local_t2p_l24298_7bbb6e4589_20 = _roots.bind(_Cell(value_20))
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
                    value_22 = _roots.keep(local_t2p_l24298_7bbb6e4589_20)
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24(state, local_t2p_l24316_1acb8c4bc7_0, local_t2p_l24317_015d6b4fe7_1, local_t2p_l24318_73474ee5a4_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_724749ea24 = True
    with state._heap.frame(state, (local_t2p_l24316_1acb8c4bc7_0, local_t2p_l24317_015d6b4fe7_1, local_t2p_l24318_73474ee5a4_2,)) as _roots:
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
                        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = local_t2p_l24316_1acb8c4bc7_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l24317_015d6b4fe7_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("items")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l24318_73474ee5a4_2.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1(state, value_8, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_6, value_19], 2))
                        local_t2p_l24319_94ac3346b0_20 = _roots.bind(_Cell(value_20))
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
                    value_22 = _roots.keep(local_t2p_l24319_94ac3346b0_20)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0(state, local_t2p_l24407_6379eee8a0_0, local_t2p_l24408_8c78a2207e_1, local_t2p_l24409_f45d4c12ec_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c88a2e835aed, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0 = True
    with state._heap.frame(state, (local_t2p_l24407_6379eee8a0_0, local_t2p_l24408_8c78a2207e_1, local_t2p_l24409_f45d4c12ec_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24407_6379eee8a0_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24407_6379eee8a0_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("prototype")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b(state, value_5, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979(state, local_t2p_l24464_1229101428_0, local_t2p_l24465_ef06c10798_1, local_t2p_l24466_11b8dc5b16_2) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979, unit_3d0c4d3b503e, unit_48c1dcfe8c6f, unit_628c875e6a60, unit_76da72ea933b, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979 = True
    with state._heap.frame(state, (local_t2p_l24464_1229101428_0, local_t2p_l24465_ef06c10798_1, local_t2p_l24466_11b8dc5b16_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24465_ef06c10798_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("groupsMap")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24466_11b8dc5b16_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l24467_3c7133aeda_13 = value_13
                _roots.scopes[-1].append(local_t2p_l24467_3c7133aeda_13)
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
                value_15 = local_t2p_l24467_3c7133aeda_13
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("find")
                _stmt_stack[-1].append(value_18)
                def value_19():
                    def invoke():
                        return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9(state)
                    def clone():
                        return value_19()
                    return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9), (state, ))
                value_20 = _roots.keep(value_19())
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_17, value_18, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23)
                value_25 = not (value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l24464_1229101428_0.get()
                        _stmt_stack[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = (value_27._fields[8].get() if value_27._addressed & (1 << 8) else value_27._fields[8])
                        _stmt_stack[-1].append(value_28)
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("set")
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l24465_ef06c10798_1.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l24466_11b8dc5b16_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        def value_38(capture0, capture1):
                            def invoke():
                                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10(state, capture0, capture1)
                            def clone():
                                value_39 = capture0.get()
                                value_40 = _storage._copy_722c8d56560652(value_39, True)
                                value_41 = _Cell(value_40)
                                value_42 = capture1.get()
                                value_43 = _storage._copy_722c8d56560652(value_42, True)
                                value_44 = _Cell(value_43)
                                return value_38(value_41, value_44)
                            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10), (state, capture0, capture1,))
                        value_45 = _roots.keep(value_38(value_34, value_37))
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_30, value_31, value_46)
                        _stmt_stack[-1].append(value_47)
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
