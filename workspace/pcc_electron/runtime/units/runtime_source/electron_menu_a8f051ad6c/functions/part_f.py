# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, local_t2p_l5_b0cb50bf84_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l5_b0cb50bf84_0.get()
            value_3 = value_2.tag
            value_4 = value_3 == 0
            value_5 = value_4
            if not value_4:
                value_6 = local_t2p_l5_b0cb50bf84_0.get()
                value_7 = value_6.tag
                value_8 = value_7 == 1
                value_5 = value_8
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l5_b0cb50bf84_0, _leaf_result))

_linked_fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541 = False
def fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541"
    global _linked_fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541, unit_3d0c4d3b503e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541 = True
    with state._heap.frame(state, (local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l10_bfb1783f2d_3 = value_3
                _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_3)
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
                    local_t2p_l11_3de17e38ad_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l11_3de17e38ad_4
                            value_7 = local_t2p_l8_73d7c64049_0.get()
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
                                value_14 = local_t2p_l10_bfb1783f2d_3
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l8_73d7c64049_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l11_3de17e38ad_4
                                value_19 = value_18
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l9_48b1474cb7_1.get()
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l11_3de17e38ad_4
                                value_26 = value_25
                                if math.isnan(value_26):
                                    value_26 = 0
                                elif math.isinf(value_26):
                                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                else:
                                    value_26 = int(value_26)
                                value_27 = int(value_26) & ((1 << 64) - 1)
                                if value_27 < 0 or value_27 >= len(value_24.cells):
                                    raise PortableFault(1, None)
                                value_28 = value_24.cells[value_27].get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_15, value_22, value_29)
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
                                value_31 = local_t2p_l11_3de17e38ad_4
                                value_32 = value_31 + 1.0
                                local_t2p_l11_3de17e38ad_4 = value_32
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
                value_33 = local_t2p_l10_bfb1783f2d_3
                _roots.operands[0].append(value_33)
                return value_33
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
def fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1"
    global _linked_fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_groupId_13984____b0d324fae1 = True
    with state._heap.frame(state, (local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l78_74f2c69a00_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_5)
                local_t2p_l79_e582939d8a_6 = value_6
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
                value_8 = local_t2p_l79_e582939d8a_6
                value_9 = value_8 > 0.0
                if value_9:
                    with _roots.heap.statement_context:
                        try:
                            value_10 = local_t2p_l79_e582939d8a_6
                            value_11 = value_10 - 1.0
                            local_t2p_l80_57d75c6e32_11 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_13 = local_t2p_l80_57d75c6e32_11
                                    value_14 = value_13 >= 0.0
                                    value_15 = value_14
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_15:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_16 = local_t2p_l77_93acd82ba8_1.get()
                                            _stmt_stack[-1].append(value_16)
                                            value_17 = _Cell(value_16)
                                            _stmt_stack[-1].append(value_17)
                                            value_18 = local_t2p_l80_57d75c6e32_11
                                            value_19 = _Cell(value_18)
                                            _stmt_stack[-1].append(value_19)
                                            value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_17, value_19)
                                            _stmt_stack[-1].append(value_20)
                                            local_t2p_l81_ac80d6242e_20 = _roots.bind(_Cell(value_20))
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
                                            value_22 = local_t2p_l81_ac80d6242e_20.get()
                                            _stmt_stack[-1].append(value_22)
                                            value_23 = _Cell(value_22)
                                            _stmt_stack[-1].append(value_23)
                                            value_24 = _Cell("type")
                                            _stmt_stack[-1].append(value_24)
                                            value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                                            _stmt_stack[-1].append(value_25)
                                            value_26 = _Cell(value_25)
                                            _stmt_stack[-1].append(value_26)
                                            value_27 = _Cell("radio")
                                            _stmt_stack[-1].append(value_27)
                                            value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_27)
                                            _stmt_stack[-1].append(value_28)
                                            value_29 = _Cell(value_28)
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_26, value_29)
                                            if value_30:
                                                def value_31():
                                                    nonlocal local_t2p_l79_e582939d8a_6, local_t2p_l80_57d75c6e32_11
                                                    with _roots.heap.statement_context:
                                                        value_32 = local_t2p_l81_ac80d6242e_20.get()
                                                        _stmt_stack[-1].append(value_32)
                                                        value_33 = _Cell(value_32)
                                                        _stmt_stack[-1].append(value_33)
                                                        value_34 = _Cell("groupId")
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        _roots.operands[0].append(value_35)
                                                        return (value_35,)
                                                _forwarded = value_31()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_36 = local_t2p_l81_ac80d6242e_20.get()
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = _Cell(value_36)
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = _Cell("type")
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = _Cell(value_39)
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = _Cell("separator")
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = _Cell(value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_40, value_43)
                                            if value_44:
                                                def value_45():
                                                    nonlocal local_t2p_l79_e582939d8a_6, local_t2p_l80_57d75c6e32_11
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                value_45()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_46 = local_t2p_l80_57d75c6e32_11
                                        value_47 = value_46 - 1.0
                                        local_t2p_l80_57d75c6e32_11 = value_47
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
                        value_48 = local_t2p_l79_e582939d8a_6
                        value_49 = local_t2p_l77_93acd82ba8_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("length")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_53)
                        value_55 = value_48 < value_54
                        if value_55:
                            with _roots.heap.statement_context:
                                try:
                                    value_56 = local_t2p_l79_e582939d8a_6
                                    local_t2p_l82_620cd159b2_56 = value_56
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        _stmt_stack.append([])
                                        try:
                                            value_58 = local_t2p_l82_620cd159b2_56
                                            value_59 = local_t2p_l77_93acd82ba8_1.get()
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell("length")
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = _Cell(value_62)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_63)
                                            value_65 = value_64 - 1.0
                                            value_66 = value_58 <= value_65
                                            value_67 = value_66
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
                                        if not value_67:
                                            break
                                        try:
                                            def value_68():
                                                nonlocal local_t2p_l79_e582939d8a_6, local_t2p_l82_620cd159b2_56
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_69 = local_t2p_l77_93acd82ba8_1.get()
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _Cell(value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = local_t2p_l82_620cd159b2_56
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_70, value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        local_t2p_l83_8862fa430a_73 = value_73
                                                        _roots.scopes[-1].append(local_t2p_l83_8862fa430a_73)
                                                    with _roots.heap.statement_context:
                                                        value_75 = local_t2p_l83_8862fa430a_73
                                                        value_76 = _Cell(value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _Cell("type")
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_76, value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _Cell("radio")
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_79, value_82)
                                                        if value_83:
                                                            with _roots.heap.statement_context:
                                                                value_84 = local_t2p_l83_8862fa430a_73
                                                                value_85 = _Cell(value_84)
                                                                _stmt_stack[-1].append(value_85)
                                                                value_86 = _Cell("groupId")
                                                                _stmt_stack[-1].append(value_86)
                                                                value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                                                                _stmt_stack[-1].append(value_87)
                                                                _roots.operands[0].append(value_87)
                                                                return (value_87,)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_88 = local_t2p_l83_8862fa430a_73
                                                        value_89 = _Cell(value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = _Cell("type")
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_89, value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = _Cell(value_91)
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = _Cell("separator")
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_93)
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _Cell(value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_92, value_95)
                                                        if value_96:
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                        else:
                                                            pass
                                            _forwarded = value_68()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_97():
                                                nonlocal local_t2p_l79_e582939d8a_6, local_t2p_l82_620cd159b2_56
                                                try:
                                                    value_98 = local_t2p_l82_620cd159b2_56
                                                    value_99 = value_98 + 1.0
                                                    local_t2p_l82_620cd159b2_56 = value_99
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_97()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        else:
                            pass
            try:
                value_100 = None
                try:
                    value_102 = local_t2p_l76_7abea40ec6_0.get()
                    if value_102 is None:
                        raise PortableFault(1, None)
                    value_103 = value_102.get()
                    value_101 = value_103
                except PortableFault as value_104:
                    value_100 = value_104
                    value_101 = None
                value_105 = local_t2p_l76_7abea40ec6_0.get()
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105.get()
                value_107 = (value_106._fields[7].get() if value_106._addressed & (1 << 7) else value_106._fields[7])
                value_108 = value_107 + 1.0
                if value_100 is not None:
                    raise value_100
                value_101._cell(7).value = value_108
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_109 = local_t2p_l76_7abea40ec6_0.get()
                _stmt_stack[-1].append(value_109)
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109.get()
                _stmt_stack[-1].append(value_110)
                value_111 = (value_110._fields[7].get() if value_110._addressed & (1 << 7) else value_110._fields[7])
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_112)
                _stmt_stack[-1].append(value_113)
                _roots.operands[0].append(value_113)
                return value_113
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
def fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3"
    global _linked_fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3, unit_232313f05355, unit_51fda80c043a, unit_5a475095fe6b, unit_628c875e6a60, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b1f6539e7382, unit_c5fed1039dd5, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3 = True
    with state._heap.frame(state, (local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l163_2b47db7f96_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("commandsMap")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l165_e9f40e69ab_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_9, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l166_17780fbaaa_15 = value_15
                _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_15)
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
                value_17 = local_t2p_l164_eedf7b2887_2.get()
                value_18 = value_17 == "_isCommandIdChecked"
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l166_17780fbaaa_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                        if value_21:
                            value_23 = local_t2p_l166_17780fbaaa_15
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("getCheckStatus")
                            _stmt_stack[-1].append(value_25)
                            def value_26():
                                def invoke():
                                    return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff(state)
                                def clone():
                                    return value_26()
                                return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff), (state, ))
                            value_27 = _roots.keep(value_26())
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_24, value_25, value_28)
                            _stmt_stack[-1].append(value_29)
                            value_22 = value_29
                        else:
                            value_30 = _Cell(False)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_22 = value_31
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
                value_32 = local_t2p_l164_eedf7b2887_2.get()
                value_33 = value_32 == "_isCommandIdEnabled"
                if value_33:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l166_17780fbaaa_15
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                            value_37 = not (value_36)
                            if value_37:
                                _stmt_stack.append([])
                                try:
                                    value_38 = _Cell(False)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    _roots.operands[0].append(value_39)
                                    return value_39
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
                            value_40 = local_t2p_l162_8080691cd2_0.get()
                            _stmt_stack[-1].append(value_40)
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = (value_41._fields[4].get() if value_41._addressed & (1 << 4) else value_41._fields[4])
                            _stmt_stack[-1].append(value_42)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                            _stmt_stack[-1].append(value_44)
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.invoke()
                            _stmt_stack[-1].append(value_45)
                            local_t2p_l167_539316a31d_45 = value_45
                            _roots.scopes[-1].append(local_t2p_l167_539316a31d_45)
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
                            value_47 = local_t2p_l166_17780fbaaa_15
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("role")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("minimize")
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_51, value_54)
                            value_56 = value_55
                            if value_55:
                                value_57 = local_t2p_l167_539316a31d_45
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_58)
                                value_56 = value_59
                            if value_56:
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l167_539316a31d_45
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("isMinimizable")
                                    _stmt_stack[-1].append(value_62)
                                    def value_63():
                                        def invoke():
                                            return fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf(state)
                                        def clone():
                                            return value_63()
                                        return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_ca313962cf), (state, ))
                                    value_64 = _roots.keep(value_63())
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_61, value_62, value_65)
                                    _stmt_stack[-1].append(value_66)
                                    _roots.operands[0].append(value_66)
                                    return value_66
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
                            value_67 = local_t2p_l166_17780fbaaa_15
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("role")
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell("togglefullscreen")
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_71, value_74)
                            value_76 = value_75
                            if value_75:
                                value_77 = local_t2p_l167_539316a31d_45
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_78)
                                value_76 = value_79
                            if value_76:
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l167_539316a31d_45
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell("isFullScreenable")
                                    _stmt_stack[-1].append(value_82)
                                    def value_83():
                                        def invoke():
                                            return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573(state)
                                        def clone():
                                            return value_83()
                                        return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573), (state, ))
                                    value_84 = _roots.keep(value_83())
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_81, value_82, value_85)
                                    _stmt_stack[-1].append(value_86)
                                    _roots.operands[0].append(value_86)
                                    return value_86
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
                            value_87 = local_t2p_l166_17780fbaaa_15
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell("role")
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell("close")
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_91, value_94)
                            value_96 = value_95
                            if value_95:
                                value_97 = local_t2p_l167_539316a31d_45
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_98)
                                value_96 = value_99
                            if value_96:
                                _stmt_stack.append([])
                                try:
                                    value_100 = local_t2p_l167_539316a31d_45
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell("isClosable")
                                    _stmt_stack[-1].append(value_102)
                                    def value_103():
                                        def invoke():
                                            return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240(state)
                                        def clone():
                                            return value_103()
                                        return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240), (state, ))
                                    value_104 = _roots.keep(value_103())
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_101, value_102, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    _roots.operands[0].append(value_106)
                                    return value_106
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
                            value_107 = local_t2p_l166_17780fbaaa_15
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell("enabled")
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                            _stmt_stack[-1].append(value_110)
                            _roots.operands[0].append(value_110)
                            return value_110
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
                value_111 = local_t2p_l164_eedf7b2887_2.get()
                value_112 = value_111 == "_getAcceleratorForCommandId"
                if value_112:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_113 = local_t2p_l166_17780fbaaa_15
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_114)
                            value_116 = not (value_115)
                            if value_116:
                                _stmt_stack.append([])
                                try:
                                    value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_117)
                                    _roots.operands[0].append(value_117)
                                    return value_117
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
                            value_118 = local_t2p_l166_17780fbaaa_15
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell("accelerator")
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_119, value_120)
                            _stmt_stack[-1].append(value_121)
                            local_t2p_l168_b0cb593167_121 = value_121
                            _roots.scopes[-1].append(local_t2p_l168_b0cb593167_121)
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
                            value_123 = local_t2p_l168_b0cb593167_121
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_124)
                            value_126 = not (value_125)
                            if value_126:
                                _stmt_stack.append([])
                                try:
                                    value_127 = local_t2p_l166_17780fbaaa_15
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell("accelerator")
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_128, value_129)
                                    _stmt_stack[-1].append(value_130)
                                    _roots.operands[0].append(value_130)
                                    return value_130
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
                            value_131 = local_t2p_l165_e9f40e69ab_3.get()
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(1.0)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_132, value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_135)
                            if value_136:
                                value_138 = local_t2p_l166_17780fbaaa_15
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell("getDefaultRoleAccelerator")
                                _stmt_stack[-1].append(value_140)
                                def value_141():
                                    def invoke():
                                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7(state)
                                    def clone():
                                        return value_141()
                                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_e3ce0a62c7), (state, ))
                                value_142 = _roots.keep(value_141())
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_139, value_140, value_143)
                                _stmt_stack[-1].append(value_144)
                                value_137 = value_144
                            else:
                                value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_145)
                                value_137 = value_145
                            _roots.operands[0].append(value_137)
                            return value_137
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
                local_t2p_l169_cfb1510321_145 = "label"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_147 = _Cell("")
                _stmt_stack[-1].append(value_147)
                value_148 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_147)
                _stmt_stack[-1].append(value_148)
                local_t2p_l170_ee05324780_148 = _roots.bind(_Cell(value_148))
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
                value_150 = local_t2p_l164_eedf7b2887_2.get()
                value_151 = value_150 == "_shouldCommandIdWorkWhenHidden"
                if value_151:
                    try:
                        local_t2p_l169_cfb1510321_145 = "acceleratorWorksWhenHidden"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_152 = _Cell(False)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_152)
                        _stmt_stack[-1].append(value_153)
                        local_t2p_l170_ee05324780_148.value = value_153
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
                        value_154 = local_t2p_l164_eedf7b2887_2.get()
                        value_155 = value_154 == "_isCommandIdVisible"
                        if value_155:
                            try:
                                local_t2p_l169_cfb1510321_145 = "visible"
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_156 = _Cell(False)
                                _stmt_stack[-1].append(value_156)
                                value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_156)
                                _stmt_stack[-1].append(value_157)
                                local_t2p_l170_ee05324780_148.value = value_157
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
                                value_158 = local_t2p_l164_eedf7b2887_2.get()
                                value_159 = value_158 == "_getAccessibilityLabelForCommandId"
                                if value_159:
                                    try:
                                        local_t2p_l169_cfb1510321_145 = "accessibilityLabel"
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_160 = local_t2p_l164_eedf7b2887_2.get()
                                        value_161 = value_160 == "_getSecondaryLabelForCommandId"
                                        if value_161:
                                            def value_162():
                                                nonlocal local_t2p_l169_cfb1510321_145
                                                try:
                                                    local_t2p_l169_cfb1510321_145 = "sublabel"
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_162()
                                        else:
                                            def value_163():
                                                nonlocal local_t2p_l169_cfb1510321_145
                                                with _roots.heap.statement_context:
                                                    value_164 = local_t2p_l164_eedf7b2887_2.get()
                                                    value_165 = value_164 == "_getIconForCommandId"
                                                    if value_165:
                                                        try:
                                                            local_t2p_l169_cfb1510321_145 = "icon"
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                                                            _stmt_stack[-1].append(value_166)
                                                            local_t2p_l170_ee05324780_148.value = value_166
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_167 = local_t2p_l164_eedf7b2887_2.get()
                                                            value_168 = value_167 == "_shouldRegisterAcceleratorForCommandId"
                                                            if value_168:
                                                                try:
                                                                    local_t2p_l169_cfb1510321_145 = "registerAccelerator"
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_169 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_169)
                                                                    value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_169)
                                                                    _stmt_stack[-1].append(value_170)
                                                                    local_t2p_l170_ee05324780_148.value = value_170
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_171 = local_t2p_l164_eedf7b2887_2.get()
                                                                    value_172 = value_171 == "_getSharingItemForCommandId"
                                                                    if value_172:
                                                                        try:
                                                                            local_t2p_l169_cfb1510321_145 = "sharingItem"
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                                                                            _stmt_stack[-1].append(value_173)
                                                                            local_t2p_l170_ee05324780_148.value = value_173
                                                                    else:
                                                                        pass
                                            value_163()
            _stmt_stack.append([])
            try:
                value_174 = local_t2p_l166_17780fbaaa_15
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_175)
                if value_176:
                    value_178 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_178)
                    value_177 = value_178
                else:
                    value_179 = local_t2p_l166_17780fbaaa_15
                    value_180 = _Cell(value_179)
                    _stmt_stack[-1].append(value_180)
                    value_181 = local_t2p_l169_cfb1510321_145
                    value_182 = _Cell(value_181)
                    _stmt_stack[-1].append(value_182)
                    value_183 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_180, value_182)
                    _stmt_stack[-1].append(value_183)
                    value_177 = value_183
                local_t2p_l171_a234491217_183 = value_177
                _roots.scopes[-1].append(local_t2p_l171_a234491217_183)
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
                value_185 = local_t2p_l171_a234491217_183
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_186)
                if value_187:
                    value_189 = local_t2p_l170_ee05324780_148.get()
                    _stmt_stack[-1].append(value_189)
                    value_188 = value_189
                else:
                    value_190 = local_t2p_l171_a234491217_183
                    value_188 = value_190
                _roots.operands[0].append(value_188)
                return value_188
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

def fn_t2p_rt_electron_menu_ts_jsElectronMenuIs_135824a993(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuIs_135824a993"
    with state._heap.frame(state, (local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l175_9a4619eb6b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l174_40543aba3e_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    _stmt_stack[-1].append(value_9)
                    value_10 = local_t2p_l175_9a4619eb6b_1.get()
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
def fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b(state, local_t2p_l176_e12fe5541c_0) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b"
    global _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b, unit_628c875e6a60, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b = True
    with state._heap.frame(state, (local_t2p_l176_e12fe5541c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l176_e12fe5541c_0.get()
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
                    value_9 = local_t2p_l176_e12fe5541c_0.get()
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
                    value_15 = local_t2p_l176_e12fe5541c_0.get()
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
                    value_21 = local_t2p_l176_e12fe5541c_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                _stmt_stack[-1].append(value_24)
                if value_19 is not None:
                    raise value_19
                value_20._cell(5).value = value_24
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45(state, local_t2p_l182_cadb927072_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45 = True
    with state._heap.frame(state, (local_t2p_l182_cadb927072_0,)) as _roots:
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
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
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
                        value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_1)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _roots.keep(_Vector([value_3, value_6], 2))
                        local_t2p_l243_ca8ea9adc4_7 = _roots.bind(_Cell(value_7))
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
                    value_9 = _roots.keep(local_t2p_l243_ca8ea9adc4_7)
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59(state, local_t2p_l291_5809a249c8_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59"
    with state._heap.frame(state, (local_t2p_l291_5809a249c8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l291_5809a249c8_0.get()
                        value_3 = _Cell(value_2)
                        value_4 = _Vector([value_3], 1)
                        local_t2p_l292_88a9b18506_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l292_88a9b18506_4)
                    value_7 = value_6
                _roots.operands[0].append(value_7)
                return value_7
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7, unit_2d0000460530, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7 = True
    with state._heap.frame(state, (local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l406_d8306e591d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l407_abe4c55afc_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l408_0278637f05_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l408_0278637f05_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_2d0000460530.fn_t2p_rt_electron_menu_ts_insert_14656____424a03fdbb(state, value_5, value_7, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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
                        local_t2p_l483_22f2ebc3d5_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l483_22f2ebc3d5_1)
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
                        local_t2p_l486_cac44bebe9_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l486_cac44bebe9_1)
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
