# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, local_t2p_l24038_386dd7ae9c_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l24038_386dd7ae9c_0.get()
            value_3 = _storage._read_tag_722c8d56560652(value_2, None)
            value_4 = value_3 == 0
            value_5 = value_4
            if not value_4:
                value_6 = local_t2p_l24038_386dd7ae9c_0.get()
                value_7 = _storage._read_tag_722c8d56560652(value_6, None)
                value_8 = value_7 == 1
                value_5 = value_8
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l24038_386dd7ae9c_0, _leaf_result))

_linked_fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541 = False
def fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, local_t2p_l24041_9914b17750_0, local_t2p_l24042_6b239757cb_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541"
    global _linked_fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541, unit_232313f05355, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541 = True
    with state._heap.frame(state, (local_t2p_l24041_9914b17750_0, local_t2p_l24042_6b239757cb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l24043_4a4551d0fe_3 = value_3
                _roots.scopes[-1].append(local_t2p_l24043_4a4551d0fe_3)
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
                try:
                    local_t2p_l24044_26648643d7_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l24044_26648643d7_4
                            value_7 = local_t2p_l24041_9914b17750_0.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_6 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l24043_4a4551d0fe_3
                                value_15 = _storage._copy_722c8d56560652(value_14, False)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l24041_9914b17750_0.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l24044_26648643d7_4
                                value_20 = value_19
                                if math.isnan(value_20):
                                    value_20 = 0
                                elif math.isinf(value_20):
                                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                else:
                                    value_20 = int(value_20)
                                value_21 = int(value_20) & ((1 << 64) - 1)
                                if value_21 < 0 or value_21 >= len(value_18.cells):
                                    raise PortableFault(1, None)
                                value_22 = value_18.cells[value_21].get()
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l24042_6b239757cb_1.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l24044_26648643d7_4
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
                                value_29 = value_25.cells[value_28].get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _storage._copy_722c8d56560652(value_29, False)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_16, value_23, value_31)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_33 = local_t2p_l24044_26648643d7_4
                                value_34 = value_33 + 1.0
                                local_t2p_l24044_26648643d7_4 = value_34
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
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
            try:
                value_35 = local_t2p_l24043_4a4551d0fe_3
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _roots.operands[0].append(value_36)
                return value_36
            finally:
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

_linked_fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1 = False
def fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1(state, local_t2p_l24109_58f5d42547_0, local_t2p_l24110_93f0a1d684_1, local_t2p_l24111_517b75b464_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1"
    global _linked_fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1 = True
    with state._heap.frame(state, (local_t2p_l24109_58f5d42547_0, local_t2p_l24110_93f0a1d684_1, local_t2p_l24111_517b75b464_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24111_517b75b464_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_6)
                local_t2p_l24112_688a5b1823_7 = value_7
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
                value_9 = local_t2p_l24112_688a5b1823_7
                value_10 = value_9 > 0.0
                if value_10:
                    with _roots.heap.statement_context:
                        try:
                            value_11 = local_t2p_l24112_688a5b1823_7
                            value_12 = value_11 - 1.0
                            local_t2p_l24113_ba87b4c809_12 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_14 = local_t2p_l24113_ba87b4c809_12
                                    value_15 = value_14 >= 0.0
                                    value_16 = value_15
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_16:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_17 = local_t2p_l24110_93f0a1d684_1.get()
                                            _stmt_stack[-1].append(value_17)
                                            value_18 = _storage._copy_722c8d56560652(value_17, False)
                                            _stmt_stack[-1].append(value_18)
                                            value_19 = _Cell(value_18)
                                            _stmt_stack[-1].append(value_19)
                                            value_20 = local_t2p_l24113_ba87b4c809_12
                                            value_21 = _Cell(value_20)
                                            _stmt_stack[-1].append(value_21)
                                            value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_19, value_21)
                                            _stmt_stack[-1].append(value_22)
                                            local_t2p_l24114_098b842901_22 = _roots.bind(_Cell(value_22))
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
                                            value_24 = local_t2p_l24114_098b842901_22.get()
                                            _stmt_stack[-1].append(value_24)
                                            value_25 = _storage._copy_722c8d56560652(value_24, False)
                                            _stmt_stack[-1].append(value_25)
                                            value_26 = _Cell(value_25)
                                            _stmt_stack[-1].append(value_26)
                                            value_27 = _Cell("type")
                                            _stmt_stack[-1].append(value_27)
                                            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, value_27)
                                            _stmt_stack[-1].append(value_28)
                                            value_29 = _Cell(value_28)
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = _Cell("radio")
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_30)
                                            _stmt_stack[-1].append(value_31)
                                            value_32 = _Cell(value_31)
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_29, value_32)
                                            if value_33:
                                                def value_34():
                                                    nonlocal local_t2p_l24112_688a5b1823_7, local_t2p_l24113_ba87b4c809_12
                                                    with _roots.heap.statement_context:
                                                        value_35 = local_t2p_l24114_098b842901_22.get()
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                                                        _stmt_stack[-1].append(value_36)
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = _Cell("groupId")
                                                        _stmt_stack[-1].append(value_38)
                                                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, value_38)
                                                        _stmt_stack[-1].append(value_39)
                                                        _roots.operands[0].append(value_39)
                                                        return (value_39,)
                                                _forwarded = value_34()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_40 = local_t2p_l24114_098b842901_22.get()
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = _storage._copy_722c8d56560652(value_40, False)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = _Cell(value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = _Cell("type")
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = _Cell(value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell("separator")
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_45, value_48)
                                            if value_49:
                                                def value_50():
                                                    nonlocal local_t2p_l24112_688a5b1823_7, local_t2p_l24113_ba87b4c809_12
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                value_50()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_51 = local_t2p_l24113_ba87b4c809_12
                                        value_52 = value_51 - 1.0
                                        local_t2p_l24113_ba87b4c809_12 = value_52
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    with _roots.heap.statement_context:
                        value_53 = local_t2p_l24112_688a5b1823_7
                        value_54 = local_t2p_l24110_93f0a1d684_1.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("length")
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_59)
                        value_61 = value_53 < value_60
                        if value_61:
                            with _roots.heap.statement_context:
                                try:
                                    value_62 = local_t2p_l24112_688a5b1823_7
                                    local_t2p_l24115_381c418d9c_62 = value_62
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        _stmt_stack.append([])
                                        try:
                                            value_64 = local_t2p_l24115_381c418d9c_62
                                            value_65 = local_t2p_l24110_93f0a1d684_1.get()
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _storage._copy_722c8d56560652(value_65, False)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _Cell(value_66)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = _Cell("length")
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = _Cell(value_69)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_70)
                                            value_72 = value_71 - 1.0
                                            value_73 = value_64 <= value_72
                                            value_74 = value_73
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
                                        if not value_74:
                                            break
                                        try:
                                            def value_75():
                                                nonlocal local_t2p_l24112_688a5b1823_7, local_t2p_l24115_381c418d9c_62
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_76 = local_t2p_l24110_93f0a1d684_1.get()
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _storage._copy_722c8d56560652(value_76, False)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = _Cell(value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = local_t2p_l24115_381c418d9c_62
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_78, value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        local_t2p_l24116_b14400c25b_81 = value_81
                                                        _roots.scopes[-1].append(local_t2p_l24116_b14400c25b_81)
                                                    with _roots.heap.statement_context:
                                                        value_83 = local_t2p_l24116_b14400c25b_81
                                                        value_84 = _storage._copy_722c8d56560652(value_83, False)
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = _Cell(value_84)
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = _Cell("type")
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, value_86)
                                                        _stmt_stack[-1].append(value_87)
                                                        value_88 = _Cell(value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = _Cell("radio")
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = _Cell(value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_88, value_91)
                                                        if value_92:
                                                            with _roots.heap.statement_context:
                                                                value_93 = local_t2p_l24116_b14400c25b_81
                                                                value_94 = _storage._copy_722c8d56560652(value_93, False)
                                                                _stmt_stack[-1].append(value_94)
                                                                value_95 = _Cell(value_94)
                                                                _stmt_stack[-1].append(value_95)
                                                                value_96 = _Cell("groupId")
                                                                _stmt_stack[-1].append(value_96)
                                                                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_95, value_96)
                                                                _stmt_stack[-1].append(value_97)
                                                                _roots.operands[0].append(value_97)
                                                                return (value_97,)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_98 = local_t2p_l24116_b14400c25b_81
                                                        value_99 = _storage._copy_722c8d56560652(value_98, False)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = _Cell(value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = _Cell("type")
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_100, value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(value_102)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = _Cell("separator")
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_103, value_106)
                                                        if value_107:
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                        else:
                                                            pass
                                            _forwarded = value_75()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_108():
                                                nonlocal local_t2p_l24112_688a5b1823_7, local_t2p_l24115_381c418d9c_62
                                                try:
                                                    value_109 = local_t2p_l24115_381c418d9c_62
                                                    value_110 = value_109 + 1.0
                                                    local_t2p_l24115_381c418d9c_62 = value_110
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_108()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        else:
                            pass
            try:
                value_111 = None
                try:
                    value_113 = local_t2p_l24109_58f5d42547_0.get()
                    if value_113 is None:
                        raise PortableFault(1, None)
                    value_114 = value_113.get()
                    value_112 = value_114
                except PortableFault as value_115:
                    value_111 = value_115
                    value_112 = None
                value_116 = local_t2p_l24109_58f5d42547_0.get()
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                value_118 = (value_117._fields[7].get() if value_117._addressed & (1 << 7) else value_117._fields[7])
                value_119 = value_118 + 1.0
                if value_111 is not None:
                    raise value_111
                value_112._cell(7).value = value_119
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l24109_58f5d42547_0.get()
                _stmt_stack[-1].append(value_120)
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120.get()
                _stmt_stack[-1].append(value_121)
                value_122 = (value_121._fields[7].get() if value_121._addressed & (1 << 7) else value_121._fields[7])
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_123)
                _stmt_stack[-1].append(value_124)
                _roots.operands[0].append(value_124)
                return value_124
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

_linked_fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3 = False
def fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3(state, local_t2p_l24195_498ca3cc58_0, local_t2p_l24196_650ae18da6_1, local_t2p_l24197_5c55a8d837_2, local_t2p_l24198_0054060458_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3"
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
    with state._heap.frame(state, (local_t2p_l24195_498ca3cc58_0, local_t2p_l24196_650ae18da6_1, local_t2p_l24197_5c55a8d837_2, local_t2p_l24198_0054060458_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24196_650ae18da6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("commandsMap")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l24198_0054060458_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l24199_5ad12c3d57_16 = value_16
                _roots.scopes[-1].append(local_t2p_l24199_5ad12c3d57_16)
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
                value_18 = local_t2p_l24197_5c55a8d837_2.get()
                value_19 = value_18 == "_isCommandIdChecked"
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l24199_5ad12c3d57_16
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22)
                        if value_23:
                            value_25 = local_t2p_l24199_5ad12c3d57_16
                            value_26 = _storage._copy_722c8d56560652(value_25, False)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("getCheckStatus")
                            _stmt_stack[-1].append(value_28)
                            def value_29():
                                def invoke():
                                    return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff(state)
                                def clone():
                                    return value_29()
                                return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff), (state, ))
                            value_30 = _roots.keep(value_29())
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_27, value_28, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_24 = value_32
                        else:
                            value_33 = _Cell(False)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_24 = value_34
                        _roots.operands[0].append(value_24)
                        return value_24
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
                value_35 = local_t2p_l24197_5c55a8d837_2.get()
                value_36 = value_35 == "_isCommandIdEnabled"
                if value_36:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l24199_5ad12c3d57_16
                            value_38 = _storage._copy_722c8d56560652(value_37, False)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39)
                            value_41 = not (value_40)
                            if value_41:
                                _stmt_stack.append([])
                                try:
                                    value_42 = _Cell(False)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    _roots.operands[0].append(value_43)
                                    return value_43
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
                            value_44 = local_t2p_l24195_498ca3cc58_0.get()
                            _stmt_stack[-1].append(value_44)
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = (value_45._fields[4].get() if value_45._addressed & (1 << 4) else value_45._fields[4])
                            _stmt_stack[-1].append(value_46)
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                            _stmt_stack[-1].append(value_48)
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.invoke()
                            _stmt_stack[-1].append(value_49)
                            local_t2p_l24200_19965e7d1b_49 = value_49
                            _roots.scopes[-1].append(local_t2p_l24200_19965e7d1b_49)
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
                            value_51 = local_t2p_l24199_5ad12c3d57_16
                            value_52 = _storage._copy_722c8d56560652(value_51, False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell("role")
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("minimize")
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_56, value_59)
                            value_61 = value_60
                            if value_60:
                                value_62 = local_t2p_l24200_19965e7d1b_49
                                value_63 = _storage._copy_722c8d56560652(value_62, False)
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_64)
                                value_61 = value_65
                            if value_61:
                                _stmt_stack.append([])
                                try:
                                    value_66 = local_t2p_l24200_19965e7d1b_49
                                    value_67 = _storage._copy_722c8d56560652(value_66, False)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell("isMinimizable")
                                    _stmt_stack[-1].append(value_69)
                                    def value_70():
                                        def invoke():
                                            return fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf(state)
                                        def clone():
                                            return value_70()
                                        return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf), (state, ))
                                    value_71 = _roots.keep(value_70())
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_68, value_69, value_72)
                                    _stmt_stack[-1].append(value_73)
                                    _roots.operands[0].append(value_73)
                                    return value_73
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
                            value_74 = local_t2p_l24199_5ad12c3d57_16
                            value_75 = _storage._copy_722c8d56560652(value_74, False)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell("role")
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_76, value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell("togglefullscreen")
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_79, value_82)
                            value_84 = value_83
                            if value_83:
                                value_85 = local_t2p_l24200_19965e7d1b_49
                                value_86 = _storage._copy_722c8d56560652(value_85, False)
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_87)
                                value_84 = value_88
                            if value_84:
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l24200_19965e7d1b_49
                                    value_90 = _storage._copy_722c8d56560652(value_89, False)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("isFullScreenable")
                                    _stmt_stack[-1].append(value_92)
                                    def value_93():
                                        def invoke():
                                            return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573(state)
                                        def clone():
                                            return value_93()
                                        return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573), (state, ))
                                    value_94 = _roots.keep(value_93())
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_91, value_92, value_95)
                                    _stmt_stack[-1].append(value_96)
                                    _roots.operands[0].append(value_96)
                                    return value_96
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
                            value_97 = local_t2p_l24199_5ad12c3d57_16
                            value_98 = _storage._copy_722c8d56560652(value_97, False)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell("role")
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell("close")
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_102, value_105)
                            value_107 = value_106
                            if value_106:
                                value_108 = local_t2p_l24200_19965e7d1b_49
                                value_109 = _storage._copy_722c8d56560652(value_108, False)
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_110)
                                value_107 = value_111
                            if value_107:
                                _stmt_stack.append([])
                                try:
                                    value_112 = local_t2p_l24200_19965e7d1b_49
                                    value_113 = _storage._copy_722c8d56560652(value_112, False)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell("isClosable")
                                    _stmt_stack[-1].append(value_115)
                                    def value_116():
                                        def invoke():
                                            return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240(state)
                                        def clone():
                                            return value_116()
                                        return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240), (state, ))
                                    value_117 = _roots.keep(value_116())
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_114, value_115, value_118)
                                    _stmt_stack[-1].append(value_119)
                                    _roots.operands[0].append(value_119)
                                    return value_119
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
                            value_120 = local_t2p_l24199_5ad12c3d57_16
                            value_121 = _storage._copy_722c8d56560652(value_120, False)
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell("enabled")
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_122, value_123)
                            _stmt_stack[-1].append(value_124)
                            _roots.operands[0].append(value_124)
                            return value_124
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
                value_125 = local_t2p_l24197_5c55a8d837_2.get()
                value_126 = value_125 == "_getAcceleratorForCommandId"
                if value_126:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_127 = local_t2p_l24199_5ad12c3d57_16
                            value_128 = _storage._copy_722c8d56560652(value_127, False)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_129)
                            value_131 = not (value_130)
                            if value_131:
                                _stmt_stack.append([])
                                try:
                                    value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_132)
                                    _roots.operands[0].append(value_132)
                                    return value_132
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
                            value_133 = local_t2p_l24199_5ad12c3d57_16
                            value_134 = _storage._copy_722c8d56560652(value_133, False)
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell("accelerator")
                            _stmt_stack[-1].append(value_136)
                            value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_135, value_136)
                            _stmt_stack[-1].append(value_137)
                            local_t2p_l24201_678108d0c5_137 = value_137
                            _roots.scopes[-1].append(local_t2p_l24201_678108d0c5_137)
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
                            value_139 = local_t2p_l24201_678108d0c5_137
                            value_140 = _storage._copy_722c8d56560652(value_139, False)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_141)
                            value_143 = not (value_142)
                            if value_143:
                                _stmt_stack.append([])
                                try:
                                    value_144 = local_t2p_l24199_5ad12c3d57_16
                                    value_145 = _storage._copy_722c8d56560652(value_144, False)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell("accelerator")
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_146, value_147)
                                    _stmt_stack[-1].append(value_148)
                                    _roots.operands[0].append(value_148)
                                    return value_148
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
                            value_149 = local_t2p_l24198_0054060458_3.get()
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(1.0)
                            _stmt_stack[-1].append(value_151)
                            value_152 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_150, value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_153)
                            if value_154:
                                value_156 = local_t2p_l24199_5ad12c3d57_16
                                value_157 = _storage._copy_722c8d56560652(value_156, False)
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = _Cell("getDefaultRoleAccelerator")
                                _stmt_stack[-1].append(value_159)
                                def value_160():
                                    def invoke():
                                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7(state)
                                    def clone():
                                        return value_160()
                                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7), (state, ))
                                value_161 = _roots.keep(value_160())
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_158, value_159, value_162)
                                _stmt_stack[-1].append(value_163)
                                value_155 = value_163
                            else:
                                value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_164)
                                value_155 = value_164
                            _roots.operands[0].append(value_155)
                            return value_155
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
            try:
                local_t2p_l24202_89fe956db0_164 = "label"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_166 = _Cell("")
                _stmt_stack[-1].append(value_166)
                value_167 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_166)
                _stmt_stack[-1].append(value_167)
                local_t2p_l24203_f94bf21dd9_167 = _roots.bind(_Cell(value_167))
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
                value_169 = local_t2p_l24197_5c55a8d837_2.get()
                value_170 = value_169 == "_shouldCommandIdWorkWhenHidden"
                if value_170:
                    try:
                        local_t2p_l24202_89fe956db0_164 = "acceleratorWorksWhenHidden"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_171 = _Cell(False)
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_171)
                        _stmt_stack[-1].append(value_172)
                        local_t2p_l24203_f94bf21dd9_167.value = _storage._store_722c8d56560652(local_t2p_l24203_f94bf21dd9_167.value, value_172)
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
                        value_173 = local_t2p_l24197_5c55a8d837_2.get()
                        value_174 = value_173 == "_isCommandIdVisible"
                        if value_174:
                            try:
                                local_t2p_l24202_89fe956db0_164 = "visible"
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_175 = _Cell(False)
                                _stmt_stack[-1].append(value_175)
                                value_176 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_175)
                                _stmt_stack[-1].append(value_176)
                                local_t2p_l24203_f94bf21dd9_167.value = _storage._store_722c8d56560652(local_t2p_l24203_f94bf21dd9_167.value, value_176)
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
                                value_177 = local_t2p_l24197_5c55a8d837_2.get()
                                value_178 = value_177 == "_getAccessibilityLabelForCommandId"
                                if value_178:
                                    try:
                                        local_t2p_l24202_89fe956db0_164 = "accessibilityLabel"
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_179 = local_t2p_l24197_5c55a8d837_2.get()
                                        value_180 = value_179 == "_getSecondaryLabelForCommandId"
                                        if value_180:
                                            def value_181():
                                                nonlocal local_t2p_l24202_89fe956db0_164
                                                try:
                                                    local_t2p_l24202_89fe956db0_164 = "sublabel"
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_181()
                                        else:
                                            def value_182():
                                                nonlocal local_t2p_l24202_89fe956db0_164
                                                with _roots.heap.statement_context:
                                                    value_183 = local_t2p_l24197_5c55a8d837_2.get()
                                                    value_184 = value_183 == "_getIconForCommandId"
                                                    if value_184:
                                                        try:
                                                            local_t2p_l24202_89fe956db0_164 = "icon"
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_185 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                                                            _stmt_stack[-1].append(value_185)
                                                            local_t2p_l24203_f94bf21dd9_167.value = _storage._store_722c8d56560652(local_t2p_l24203_f94bf21dd9_167.value, value_185)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_186 = local_t2p_l24197_5c55a8d837_2.get()
                                                            value_187 = value_186 == "_shouldRegisterAcceleratorForCommandId"
                                                            if value_187:
                                                                try:
                                                                    local_t2p_l24202_89fe956db0_164 = "registerAccelerator"
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_188 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_188)
                                                                    _stmt_stack[-1].append(value_189)
                                                                    local_t2p_l24203_f94bf21dd9_167.value = _storage._store_722c8d56560652(local_t2p_l24203_f94bf21dd9_167.value, value_189)
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_190 = local_t2p_l24197_5c55a8d837_2.get()
                                                                    value_191 = value_190 == "_getSharingItemForCommandId"
                                                                    if value_191:
                                                                        try:
                                                                            local_t2p_l24202_89fe956db0_164 = "sharingItem"
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_192 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                                                                            _stmt_stack[-1].append(value_192)
                                                                            local_t2p_l24203_f94bf21dd9_167.value = _storage._store_722c8d56560652(local_t2p_l24203_f94bf21dd9_167.value, value_192)
                                                                    else:
                                                                        pass
                                            value_182()
            _stmt_stack.append([])
            try:
                value_193 = local_t2p_l24199_5ad12c3d57_16
                value_194 = _storage._copy_722c8d56560652(value_193, False)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_195)
                if value_196:
                    value_198 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_198)
                    value_197 = value_198
                else:
                    value_199 = local_t2p_l24199_5ad12c3d57_16
                    value_200 = _storage._copy_722c8d56560652(value_199, False)
                    _stmt_stack[-1].append(value_200)
                    value_201 = _Cell(value_200)
                    _stmt_stack[-1].append(value_201)
                    value_202 = local_t2p_l24202_89fe956db0_164
                    value_203 = _Cell(value_202)
                    _stmt_stack[-1].append(value_203)
                    value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_201, value_203)
                    _stmt_stack[-1].append(value_204)
                    value_197 = value_204
                local_t2p_l24204_5d4e2f57ec_204 = value_197
                _roots.scopes[-1].append(local_t2p_l24204_5d4e2f57ec_204)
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
                value_206 = local_t2p_l24204_5d4e2f57ec_204
                value_207 = _storage._copy_722c8d56560652(value_206, False)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_208)
                if value_209:
                    value_211 = local_t2p_l24203_f94bf21dd9_167.get()
                    _stmt_stack[-1].append(value_211)
                    value_212 = _storage._copy_722c8d56560652(value_211, False)
                    _stmt_stack[-1].append(value_212)
                    value_210 = value_212
                else:
                    value_213 = local_t2p_l24204_5d4e2f57ec_204
                    value_214 = _storage._copy_722c8d56560652(value_213, False)
                    _stmt_stack[-1].append(value_214)
                    value_210 = value_214
                _roots.operands[0].append(value_210)
                return value_210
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

def fn_t2p_rt_electron_menu_ts_jsElectronMenuIs_135824a993(state, local_t2p_l24207_d30760bbdf_0, local_t2p_l24208_36b84555d2_1) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuIs_135824a993"
    with state._heap.frame(state, (local_t2p_l24207_d30760bbdf_0, local_t2p_l24208_36b84555d2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24208_36b84555d2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l24207_d30760bbdf_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    _stmt_stack[-1].append(value_9)
                    value_10 = local_t2p_l24208_36b84555d2_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10.tag != 7:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _stmt_stack[-1].append(value_11)
                    if not isinstance(value_9, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
                    value_12 = id(value_11) in value_9.entries
                    value_6 = value_12
                return value_6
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

_linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b = False
def fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b(state, local_t2p_l24209_de57d12166_0) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b"
    global _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b, unit_628c875e6a60, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b = True
    with state._heap.frame(state, (local_t2p_l24209_de57d12166_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l24209_de57d12166_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(12).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l24209_de57d12166_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = _roots.keep(_WeakMap(state._heap))
                if value_7 is not None:
                    raise value_7
                value_8._cell(0).value = value_12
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
                value_13 = None
                try:
                    value_15 = local_t2p_l24209_de57d12166_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde(state)
                _stmt_stack[-1].append(value_18)
                if value_13 is not None:
                    raise value_13
                value_14._cell(4).value = value_18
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
                value_19 = None
                try:
                    value_21 = local_t2p_l24209_de57d12166_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_24)
                if value_19 is not None:
                    raise value_19
                value_20._cell(5).value = _storage._store_722c8d56560652(value_20._cell(5).value, value_24)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45(state, local_t2p_l24215_47f4d10964_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45 = True
    with state._heap.frame(state, (local_t2p_l24215_47f4d10964_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("checked")
                        _stmt_stack[-1].append(value_1)
                        value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_1)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _roots.keep(_Vector([value_3, value_6], 2))
                        local_t2p_l24276_b825f9b492_7 = _roots.bind(_Cell(value_7))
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
                    value_9 = _roots.keep(local_t2p_l24276_b825f9b492_7)
                    value_10 = value_9
                _roots.operands[0].append(value_10)
                return value_10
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59(state, local_t2p_l24324_29aa36bb4e_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59"
    with state._heap.frame(state, (local_t2p_l24324_29aa36bb4e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l24324_29aa36bb4e_0.get()
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l24325_e477fe639e_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l24325_e477fe639e_5)
                    value_8 = value_7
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7(state, local_t2p_l24439_1e2df66c47_0, local_t2p_l24440_d4f6fa9790_1, local_t2p_l24441_34acc6bb30_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7, unit_2d0000460530, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7 = True
    with state._heap.frame(state, (local_t2p_l24439_1e2df66c47_0, local_t2p_l24440_d4f6fa9790_1, local_t2p_l24441_34acc6bb30_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24439_1e2df66c47_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24440_d4f6fa9790_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l24441_34acc6bb30_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l24441_34acc6bb30_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2d0000460530.fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb(state, value_5, value_8, value_13, value_18)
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l24516_3823734081_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l24516_3823734081_1)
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l24519_f801e3e8db_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l24519_f801e3e8db_1)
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
