# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675 = False
def fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675(state, local_t2p_l24158_531115c568_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675"
    global _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675, unit_014c0c98be34, unit_0b1c3bff8510, unit_232313f05355, unit_2d0000460530, unit_35b2ab2ca7b5, unit_42844f8c6129, unit_48c1dcfe8c6f, unit_51fda80c043a, unit_5a475095fe6b, unit_5ef36eae3f83, unit_628c875e6a60, unit_63d147cc25ef, unit_6d494b0c8e2e, unit_73e301235121, unit_7b3fe7ddb961, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b1f6539e7382, unit_bc6881a8b4aa, unit_be57b8cdc201, unit_be9386bb7eab, unit_c2a8bed8a9b9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675:
        from pcc_electron.runtime.units.runtime_source import electron_menu_metadata_11315281d0 as unit_014c0c98be34
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_9 as unit_35b2ab2ca7b5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_2 as unit_5ef36eae3f83
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_0 as unit_63d147cc25ef
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c import types as unit_be9386bb7eab
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675 = True
    with state._heap.frame(state, (local_t2p_l24158_531115c568_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24158_531115c568_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l24159_18d31c2efa_9 = _roots.bind(_Cell(value_9))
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = _roots.keep(_WeakMap(state._heap))
                        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l24159_18d31c2efa_9.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde(state)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb(state)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        with _roots.heap.scope_context:
                            try:
                                value_20 = _Vector([], 0)
                                local_t2p_l24160_cd04ac7727_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l24160_cd04ac7727_20)
                            value_23 = value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_19, value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = _Vector([], 0)
                                local_t2p_l24161_e07a99bf80_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l24161_e07a99bf80_26)
                            value_29 = value_28
                        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba(state)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _roots.keep(unit_be9386bb7eab.Type_t2p_rt_electron_menu_ts_JsElectronMenu_1_fa5054da7c(value_11, value_12, value_13, value_15, value_16, value_17, 0.0, 0.0, value_25, value_29, value_30, value_31, True))
                        local_t2p_l24162_152f8ec3d1_32 = _roots.bind(_Cell(value_32))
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
                    value_34 = _roots.keep(local_t2p_l24162_152f8ec3d1_32)
                    value_35 = value_34
                local_t2p_l24163_a54093bd5b_35 = _roots.bind(_Cell(value_35))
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
                value_37 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuR_acefdf0e12(state)
                _stmt_stack[-1].append(value_37)
                local_t2p_l24164_783c4bfaea_37 = value_37
                _roots.scopes[-1].append(local_t2p_l24164_783c4bfaea_37)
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
                try:
                    local_t2p_l24165_3348f45bb2_38 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_40 = local_t2p_l24165_3348f45bb2_38
                            value_41 = local_t2p_l24164_783c4bfaea_37
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41.get()
                            value_43 = len(value_42.cells)
                            value_44 = int(value_43) & ((1 << 64) - 1)
                            value_45 = float(value_44)
                            value_46 = value_40 < value_45
                            value_47 = value_46
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_47:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_48 = local_t2p_l24164_783c4bfaea_37
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    value_50 = local_t2p_l24165_3348f45bb2_38
                                    value_51 = value_50
                                    if math.isnan(value_51):
                                        value_51 = 0
                                    elif math.isinf(value_51):
                                        value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                    else:
                                        value_51 = int(value_51)
                                    value_52 = int(value_51) & ((1 << 64) - 1)
                                    if value_52 < 0 or value_52 >= len(value_49.cells):
                                        raise PortableFault(1, None)
                                    value_53 = value_49.cells[value_52].get()
                                    local_t2p_l24166_c1c9b14f91_53 = _roots.bind(_Cell(value_53))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_55 = local_t2p_l24166_c1c9b14f91_53.get()
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                                    local_t2p_l24167_53bc75b8ad_57 = value_57
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l24166_c1c9b14f91_53.get()
                                    _stmt_stack[-1].append(value_59)
                                    if value_59 is None:
                                        raise PortableFault(1, None)
                                    value_60 = value_59.get()
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = (value_60._fields[7].get() if value_60._addressed & (1 << 7) else value_60._fields[7])
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_be57b8cdc201.fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf(state, value_62, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    local_t2p_l24168_437c999e76_65 = _roots.bind(_Cell(value_65))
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
                                    value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_67)
                                    local_t2p_l24169_15f99e49af_67 = _roots.bind(_Cell(value_67))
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
                                    value_69 = local_t2p_l24163_a54093bd5b_35.get()
                                    _stmt_stack[-1].append(value_69)
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = (value_70._fields[9].get() if value_70._addressed & (1 << 9) else value_70._fields[9])
                                    _stmt_stack[-1].append(value_71)
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    _stmt_stack[-1].append(value_72)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_73 = local_t2p_l24166_c1c9b14f91_53.get()
                                            value_74 = local_t2p_l24168_437c999e76_65.get()
                                            value_75 = _storage._copy_722c8d56560652(value_74, False)
                                            value_76 = unit_be9386bb7eab.Type_t2p_rt_electron_menu_ts_JsMenuRoleValue__a2d5ca752c(value_73, value_75)
                                            local_t2p_l24170_e85cb4ed0a_76 = _roots.bind(_Cell(value_76))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_78 = _roots.keep(local_t2p_l24170_e85cb4ed0a_76)
                                        value_79 = value_78
                                    value_80 = value_72.capacity
                                    try:
                                        value_72.cells.append(_Cell(value_79))
                                        value_81 = len(value_72.cells)
                                        value_72.capacity = value_80 if value_81 <= value_80 else max(value_81, max(1, value_80 * 2))
                                        if value_72.capacity != value_80:
                                            value_72.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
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
                                    value_82 = local_t2p_l24163_a54093bd5b_35.get()
                                    _stmt_stack[-1].append(value_82)
                                    if value_82 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = (value_83._fields[10].get() if value_83._addressed & (1 << 10) else value_83._fields[10])
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _storage._copy_722c8d56560652(value_84, False)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l24167_53bc75b8ad_57
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = local_t2p_l24169_15f99e49af_67.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _storage._copy_722c8d56560652(value_89, False)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_86, value_88, value_91)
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
                                    value_93 = local_t2p_l24167_53bc75b8ad_57
                                    value_94 = value_93 == "appmenu"
                                    value_95 = value_94
                                    if not value_94:
                                        value_96 = local_t2p_l24167_53bc75b8ad_57
                                        value_97 = value_96 == "about"
                                        value_95 = value_97
                                    value_98 = value_95
                                    if not value_95:
                                        value_99 = local_t2p_l24167_53bc75b8ad_57
                                        value_100 = value_99 == "hide"
                                        value_98 = value_100
                                    value_101 = value_98
                                    if not value_98:
                                        value_102 = local_t2p_l24167_53bc75b8ad_57
                                        value_103 = value_102 == "quit"
                                        value_101 = value_103
                                    if value_101:
                                        def value_104():
                                            nonlocal local_t2p_l24165_3348f45bb2_38, local_t2p_l24167_53bc75b8ad_57
                                            with _roots.heap.statement_context:
                                                value_105 = local_t2p_l24169_15f99e49af_67.get()
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = _storage._copy_722c8d56560652(value_105, False)
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = _Cell(value_106)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _Cell("label")
                                                _stmt_stack[-1].append(value_108)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_109 = _Cell("get")
                                                        value_110 = _Cell("enumerable")
                                                        value_111 = _Cell("configurable")
                                                        value_112 = _Vector([value_109, value_110, value_111], 3)
                                                        local_t2p_l24171_e3b15ba40a_112 = _roots.bind(_Cell(value_112))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_114 = _roots.keep(local_t2p_l24171_e3b15ba40a_112)
                                                    value_115 = value_114
                                                value_116 = _Cell(value_115)
                                                _stmt_stack[-1].append(value_116)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_117 = _Cell("get label")
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = local_t2p_l24167_53bc75b8ad_57
                                                        value_120 = _Cell(value_119)
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_roleLabelText_49_1a94c21975(state, value_120)
                                                        value_122 = _Cell(value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = local_t2p_l24163_a54093bd5b_35.get()
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = _Cell(value_123)
                                                        _stmt_stack[-1].append(value_124)
                                                        value_125 = local_t2p_l24167_53bc75b8ad_57
                                                        value_126 = _Cell(value_125)
                                                        _stmt_stack[-1].append(value_126)
                                                        def value_127(capture0, capture1):
                                                            def invoke(argument2, argument3):
                                                                return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                value_128 = capture0.get()
                                                                value_129 = _Cell(value_128)
                                                                value_130 = capture1.get()
                                                                value_131 = _Cell(value_130)
                                                                return value_127(value_129, value_131)
                                                            return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376), (state, capture0, capture1,))
                                                        value_132 = _roots.keep(value_127(value_124, value_126))
                                                        value_133 = _Cell(value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_117, value_118, value_122, value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _Cell(value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = _Cell(True)
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_136)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = _Cell(True)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = _Cell(value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = _roots.keep(_Vector([value_135, value_138, value_141], 3))
                                                        local_t2p_l24172_acc482a880_142 = _roots.bind(_Cell(value_142))
                                                    value_144 = _roots.keep(local_t2p_l24172_acc482a880_142)
                                                    value_145 = value_144
                                                value_146 = _Cell(value_145)
                                                _stmt_stack[-1].append(value_146)
                                                value_147 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_116, value_146)
                                                _stmt_stack[-1].append(value_147)
                                                value_148 = _Cell(value_147)
                                                _stmt_stack[-1].append(value_148)
                                                value_149 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_107, value_108, value_148)
                                        value_104()
                                    else:
                                        def value_150():
                                            nonlocal local_t2p_l24165_3348f45bb2_38, local_t2p_l24167_53bc75b8ad_57
                                            _stmt_stack.append([])
                                            try:
                                                value_151 = local_t2p_l24169_15f99e49af_67.get()
                                                _stmt_stack[-1].append(value_151)
                                                value_152 = _storage._copy_722c8d56560652(value_151, False)
                                                _stmt_stack[-1].append(value_152)
                                                value_153 = _Cell(value_152)
                                                _stmt_stack[-1].append(value_153)
                                                value_154 = _Cell("label")
                                                _stmt_stack[-1].append(value_154)
                                                value_155 = local_t2p_l24166_c1c9b14f91_53.get()
                                                _stmt_stack[-1].append(value_155)
                                                if value_155 is None:
                                                    raise PortableFault(1, None)
                                                value_156 = value_155.get()
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = (value_156._fields[1].get() if value_156._addressed & (1 << 1) else value_156._fields[1])
                                                value_158 = _Cell(value_157)
                                                _stmt_stack[-1].append(value_158)
                                                value_159 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_158)
                                                _stmt_stack[-1].append(value_159)
                                                value_160 = _Cell(value_159)
                                                _stmt_stack[-1].append(value_160)
                                                value_161 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_153, value_154, value_160)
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
                                        value_150()
                                _stmt_stack.append([])
                                try:
                                    value_162 = local_t2p_l24166_c1c9b14f91_53.get()
                                    _stmt_stack[-1].append(value_162)
                                    if value_162 is None:
                                        raise PortableFault(1, None)
                                    value_163 = value_162.get()
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = (value_163._fields[3].get() if value_163._addressed & (1 << 3) else value_163._fields[3])
                                    if value_164:
                                        def value_165():
                                            nonlocal local_t2p_l24165_3348f45bb2_38, local_t2p_l24167_53bc75b8ad_57
                                            _stmt_stack.append([])
                                            try:
                                                value_166 = local_t2p_l24169_15f99e49af_67.get()
                                                _stmt_stack[-1].append(value_166)
                                                value_167 = _storage._copy_722c8d56560652(value_166, False)
                                                _stmt_stack[-1].append(value_167)
                                                value_168 = _Cell(value_167)
                                                _stmt_stack[-1].append(value_168)
                                                value_169 = _Cell("accelerator")
                                                _stmt_stack[-1].append(value_169)
                                                value_170 = local_t2p_l24166_c1c9b14f91_53.get()
                                                _stmt_stack[-1].append(value_170)
                                                if value_170 is None:
                                                    raise PortableFault(1, None)
                                                value_171 = value_170.get()
                                                _stmt_stack[-1].append(value_171)
                                                value_172 = (value_171._fields[4].get() if value_171._addressed & (1 << 4) else value_171._fields[4])
                                                value_173 = _Cell(value_172)
                                                _stmt_stack[-1].append(value_173)
                                                value_174 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_173)
                                                _stmt_stack[-1].append(value_174)
                                                value_175 = _Cell(value_174)
                                                _stmt_stack[-1].append(value_175)
                                                value_176 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_168, value_169, value_175)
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
                                        value_165()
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
                                    value_177 = local_t2p_l24166_c1c9b14f91_53.get()
                                    _stmt_stack[-1].append(value_177)
                                    if value_177 is None:
                                        raise PortableFault(1, None)
                                    value_178 = value_177.get()
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = (value_178._fields[5].get() if value_178._addressed & (1 << 5) else value_178._fields[5])
                                    value_180 = not (value_179)
                                    if value_180:
                                        def value_181():
                                            nonlocal local_t2p_l24165_3348f45bb2_38, local_t2p_l24167_53bc75b8ad_57
                                            _stmt_stack.append([])
                                            try:
                                                value_182 = local_t2p_l24169_15f99e49af_67.get()
                                                _stmt_stack[-1].append(value_182)
                                                value_183 = _storage._copy_722c8d56560652(value_182, False)
                                                _stmt_stack[-1].append(value_183)
                                                value_184 = _Cell(value_183)
                                                _stmt_stack[-1].append(value_184)
                                                value_185 = _Cell("registerAccelerator")
                                                _stmt_stack[-1].append(value_185)
                                                value_186 = _Cell(False)
                                                _stmt_stack[-1].append(value_186)
                                                value_187 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_186)
                                                _stmt_stack[-1].append(value_187)
                                                value_188 = _Cell(value_187)
                                                _stmt_stack[-1].append(value_188)
                                                value_189 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_184, value_185, value_188)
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
                                        value_181()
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
                                    value_190 = local_t2p_l24168_437c999e76_65.get()
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _storage._read_tag_722c8d56560652(value_190, _roots.operands[-1])
                                    value_192 = value_191 != 1
                                    if value_192:
                                        def value_193():
                                            nonlocal local_t2p_l24165_3348f45bb2_38, local_t2p_l24167_53bc75b8ad_57
                                            _stmt_stack.append([])
                                            try:
                                                value_194 = local_t2p_l24169_15f99e49af_67.get()
                                                _stmt_stack[-1].append(value_194)
                                                value_195 = _storage._copy_722c8d56560652(value_194, False)
                                                _stmt_stack[-1].append(value_195)
                                                value_196 = _Cell(value_195)
                                                _stmt_stack[-1].append(value_196)
                                                value_197 = _Cell("submenu")
                                                _stmt_stack[-1].append(value_197)
                                                value_198 = local_t2p_l24168_437c999e76_65.get()
                                                _stmt_stack[-1].append(value_198)
                                                value_199 = _storage._copy_722c8d56560652(value_198, False)
                                                _stmt_stack[-1].append(value_199)
                                                value_200 = _Cell(value_199)
                                                _stmt_stack[-1].append(value_200)
                                                value_201 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_196, value_197, value_200)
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
                                        value_193()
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
                                    value_202 = local_t2p_l24167_53bc75b8ad_57
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197(state, value_205)
                                    if value_206:
                                        def value_207():
                                            nonlocal local_t2p_l24165_3348f45bb2_38, local_t2p_l24167_53bc75b8ad_57
                                            _stmt_stack.append([])
                                            try:
                                                value_208 = local_t2p_l24169_15f99e49af_67.get()
                                                _stmt_stack[-1].append(value_208)
                                                value_209 = _storage._copy_722c8d56560652(value_208, False)
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = _Cell(value_209)
                                                _stmt_stack[-1].append(value_210)
                                                value_211 = _Cell("nonNativeMacOSRole")
                                                _stmt_stack[-1].append(value_211)
                                                value_212 = _Cell(True)
                                                _stmt_stack[-1].append(value_212)
                                                value_213 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_212)
                                                _stmt_stack[-1].append(value_213)
                                                value_214 = _Cell(value_213)
                                                _stmt_stack[-1].append(value_214)
                                                value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_210, value_211, value_214)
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
                                        value_207()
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
                                with _roots.heap.statement_context:
                                    value_216 = local_t2p_l24166_c1c9b14f91_53.get()
                                    _stmt_stack[-1].append(value_216)
                                    if value_216 is None:
                                        raise PortableFault(1, None)
                                    value_217 = value_216.get()
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = (value_217._fields[6].get() if value_217._addressed & (1 << 6) else value_217._fields[6])
                                    if value_218:
                                        def value_219():
                                            nonlocal local_t2p_l24165_3348f45bb2_38, local_t2p_l24167_53bc75b8ad_57
                                            with _roots.heap.statement_context:
                                                value_220 = local_t2p_l24169_15f99e49af_67.get()
                                                _stmt_stack[-1].append(value_220)
                                                value_221 = _storage._copy_722c8d56560652(value_220, False)
                                                _stmt_stack[-1].append(value_221)
                                                value_222 = _Cell(value_221)
                                                _stmt_stack[-1].append(value_222)
                                                value_223 = _Cell("checked")
                                                _stmt_stack[-1].append(value_223)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_224 = _Cell("get")
                                                        value_225 = _Cell("enumerable")
                                                        value_226 = _Cell("configurable")
                                                        value_227 = _Vector([value_224, value_225, value_226], 3)
                                                        local_t2p_l24173_0e5fc6d2b7_227 = _roots.bind(_Cell(value_227))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_229 = _roots.keep(local_t2p_l24173_0e5fc6d2b7_227)
                                                    value_230 = value_229
                                                value_231 = _Cell(value_230)
                                                _stmt_stack[-1].append(value_231)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_232 = _Cell("get checked")
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = _Cell("get checked(){const e=o.webContents.getFocusedWebContents();return(e?e.session:o.session.defaultSession).spellCheckerEnabled}")
                                                        _stmt_stack[-1].append(value_234)
                                                        value_235 = local_t2p_l24163_a54093bd5b_35.get()
                                                        _stmt_stack[-1].append(value_235)
                                                        value_236 = _Cell(value_235)
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = local_t2p_l24167_53bc75b8ad_57
                                                        value_238 = _Cell(value_237)
                                                        _stmt_stack[-1].append(value_238)
                                                        def value_239(capture0, capture1):
                                                            def invoke(argument2, argument3):
                                                                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                value_240 = capture0.get()
                                                                value_241 = _Cell(value_240)
                                                                value_242 = capture1.get()
                                                                value_243 = _Cell(value_242)
                                                                return value_239(value_241, value_243)
                                                            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6), (state, capture0, capture1,))
                                                        value_244 = _roots.keep(value_239(value_236, value_238))
                                                        value_245 = _Cell(value_244)
                                                        _stmt_stack[-1].append(value_245)
                                                        value_246 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_232, value_233, value_234, value_245)
                                                        _stmt_stack[-1].append(value_246)
                                                        value_247 = _Cell(value_246)
                                                        _stmt_stack[-1].append(value_247)
                                                        value_248 = _Cell(True)
                                                        _stmt_stack[-1].append(value_248)
                                                        value_249 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_248)
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = _Cell(value_249)
                                                        _stmt_stack[-1].append(value_250)
                                                        value_251 = _Cell(True)
                                                        _stmt_stack[-1].append(value_251)
                                                        value_252 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_251)
                                                        _stmt_stack[-1].append(value_252)
                                                        value_253 = _Cell(value_252)
                                                        _stmt_stack[-1].append(value_253)
                                                        value_254 = _roots.keep(_Vector([value_247, value_250, value_253], 3))
                                                        local_t2p_l24174_3e351f329c_254 = _roots.bind(_Cell(value_254))
                                                    value_256 = _roots.keep(local_t2p_l24174_3e351f329c_254)
                                                    value_257 = value_256
                                                value_258 = _Cell(value_257)
                                                _stmt_stack[-1].append(value_258)
                                                value_259 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_231, value_258)
                                                _stmt_stack[-1].append(value_259)
                                                value_260 = _Cell(value_259)
                                                _stmt_stack[-1].append(value_260)
                                                value_261 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_222, value_223, value_260)
                                        value_219()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_262 = local_t2p_l24165_3348f45bb2_38
                                value_263 = value_262 + 1.0
                                local_t2p_l24165_3348f45bb2_38 = value_263
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_264 = None
                try:
                    value_266 = local_t2p_l24163_a54093bd5b_35.get()
                    _stmt_stack[-1].append(value_266)
                    if value_266 is None:
                        raise PortableFault(1, None)
                    value_267 = value_266.get()
                    _stmt_stack[-1].append(value_267)
                    value_265 = value_267
                except PortableFault as value_268:
                    value_264 = value_268
                    value_265 = None
                value_269 = _Cell("Menu")
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(0.0)
                _stmt_stack[-1].append(value_270)
                value_271 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                def value_273(capture0):
                    def invoke(argument1, argument2):
                        return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_274 = capture0.get()
                        value_275 = _Cell(value_274)
                        return value_273(value_275)
                    return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0), (state, capture0,))
                value_276 = _roots.keep(value_273(value_272))
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                def value_280(capture0):
                    def invoke(argument1, argument2):
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_281 = capture0.get()
                        value_282 = _Cell(value_281)
                        return value_280(value_282)
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9), (state, capture0,))
                value_283 = _roots.keep(value_280(value_279))
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell("function Menu() { [native code] }")
                _stmt_stack[-1].append(value_285)
                value_286 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_269, value_270, value_277, value_284, value_285)
                _stmt_stack[-1].append(value_286)
                if value_264 is not None:
                    raise value_264
                value_265._cell(1).value = _storage._store_722c8d56560652(value_265._cell(1).value, value_286)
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
                value_287 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_287)
                if value_287 is None:
                    raise PortableFault(1, None)
                value_288 = value_287.get()
                _stmt_stack[-1].append(value_288)
                value_289 = (value_288._fields[1].get() if value_288._addressed & (1 << 1) else value_288._fields[1])
                _stmt_stack[-1].append(value_289)
                value_290 = _storage._read_tag_722c8d56560652(value_289, _roots.operands[-1])
                value_291 = value_290 == 7
                if value_291:
                    _stmt_stack.append([])
                    try:
                        value_292 = local_t2p_l24163_a54093bd5b_35.get()
                        _stmt_stack[-1].append(value_292)
                        if value_292 is None:
                            raise PortableFault(1, None)
                        value_293 = value_292.get()
                        _stmt_stack[-1].append(value_293)
                        value_294 = (value_293._fields[1].get() if value_293._addressed & (1 << 1) else value_293._fields[1])
                        _stmt_stack[-1].append(value_294)
                        if value_294.tag != 7:
                            raise PortableFault(1, None)
                        value_295 = value_294._read(0)
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell("prototype")
                        _stmt_stack[-1].append(value_297)
                        value_298 = local_t2p_l24159_18d31c2efa_9.get()
                        _stmt_stack[-1].append(value_298)
                        value_299 = _storage._copy_722c8d56560652(value_298, False)
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell(False)
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell(True)
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(False)
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_296, value_297, value_300, value_301, value_302, value_303)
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
                value_305 = local_t2p_l24159_18d31c2efa_9.get()
                _stmt_stack[-1].append(value_305)
                value_306 = _storage._read_tag_722c8d56560652(value_305, _roots.operands[-1])
                value_307 = value_306 == 7
                if value_307:
                    _stmt_stack.append([])
                    try:
                        value_308 = local_t2p_l24159_18d31c2efa_9.get()
                        _stmt_stack[-1].append(value_308)
                        if value_308.tag != 7:
                            raise PortableFault(1, None)
                        value_309 = value_308._read(0)
                        _stmt_stack[-1].append(value_309)
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell("constructor")
                        _stmt_stack[-1].append(value_311)
                        value_312 = local_t2p_l24163_a54093bd5b_35.get()
                        _stmt_stack[-1].append(value_312)
                        if value_312 is None:
                            raise PortableFault(1, None)
                        value_313 = value_312.get()
                        _stmt_stack[-1].append(value_313)
                        value_314 = (value_313._fields[1].get() if value_313._addressed & (1 << 1) else value_313._fields[1])
                        _stmt_stack[-1].append(value_314)
                        value_315 = _storage._copy_722c8d56560652(value_314, False)
                        _stmt_stack[-1].append(value_315)
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell(False)
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell(True)
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(True)
                        _stmt_stack[-1].append(value_319)
                        value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_310, value_311, value_316, value_317, value_318, value_319)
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
                value_321 = None
                try:
                    value_323 = local_t2p_l24163_a54093bd5b_35.get()
                    _stmt_stack[-1].append(value_323)
                    if value_323 is None:
                        raise PortableFault(1, None)
                    value_324 = value_323.get()
                    _stmt_stack[-1].append(value_324)
                    value_322 = value_324
                except PortableFault as value_325:
                    value_321 = value_325
                    value_322 = None
                value_326 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell(value_326)
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell("MenuItem")
                _stmt_stack[-1].append(value_328)
                value_329 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_329)
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                def value_331(capture0):
                    def invoke(argument1, argument2):
                        return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_332 = capture0.get()
                        value_333 = _Cell(value_332)
                        return value_331(value_333)
                    return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849), (state, capture0,))
                value_334 = _roots.keep(value_331(value_330))
                value_335 = _Cell(value_334)
                _stmt_stack[-1].append(value_335)
                value_336 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a(state, value_327, value_328, value_335)
                _stmt_stack[-1].append(value_336)
                if value_321 is not None:
                    raise value_321
                value_322._cell(2).value = _storage._store_722c8d56560652(value_322._cell(2).value, value_336)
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
                value_337 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_337)
                if value_337 is None:
                    raise PortableFault(1, None)
                value_338 = value_337.get()
                _stmt_stack[-1].append(value_338)
                value_339 = (value_338._fields[2].get() if value_338._addressed & (1 << 2) else value_338._fields[2])
                _stmt_stack[-1].append(value_339)
                value_340 = _storage._copy_722c8d56560652(value_339, False)
                _stmt_stack[-1].append(value_340)
                value_341 = _Cell(value_340)
                _stmt_stack[-1].append(value_341)
                value_342 = _Cell("prototype")
                _stmt_stack[-1].append(value_342)
                value_343 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_341, value_342)
                _stmt_stack[-1].append(value_343)
                local_t2p_l24175_8274956c85_343 = value_343
                _roots.scopes[-1].append(local_t2p_l24175_8274956c85_343)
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
                value_345 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuT_dfeb4dd15d(state)
                _stmt_stack[-1].append(value_345)
                local_t2p_l24176_83f62aaaac_345 = value_345
                _roots.scopes[-1].append(local_t2p_l24176_83f62aaaac_345)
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
                with _roots.heap.scope_context:
                    try:
                        value_347 = _Vector([], 0)
                        local_t2p_l24177_fd3c258dbc_347 = _roots.bind(_Cell(value_347))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_349 = _roots.keep(local_t2p_l24177_fd3c258dbc_347)
                    value_350 = value_349
                local_t2p_l24178_3b569e400d_350 = value_350
                _roots.scopes[-1].append(local_t2p_l24178_3b569e400d_350)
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
                    local_t2p_l24179_44d3d5e99d_351 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_353 = local_t2p_l24179_44d3d5e99d_351
                            value_354 = local_t2p_l24176_83f62aaaac_345
                            if value_354 is None:
                                raise PortableFault(1, None)
                            value_355 = value_354.get()
                            value_356 = len(value_355.cells)
                            value_357 = int(value_356) & ((1 << 64) - 1)
                            value_358 = float(value_357)
                            value_359 = value_353 < value_358
                            value_360 = value_359
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_360:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_361 = local_t2p_l24178_3b569e400d_350
                                if value_361 is None:
                                    raise PortableFault(1, None)
                                value_362 = value_361.get()
                                _stmt_stack[-1].append(value_362)
                                value_363 = local_t2p_l24176_83f62aaaac_345
                                if value_363 is None:
                                    raise PortableFault(1, None)
                                value_364 = value_363.get()
                                _stmt_stack[-1].append(value_364)
                                value_365 = local_t2p_l24179_44d3d5e99d_351
                                value_366 = value_365
                                if math.isnan(value_366):
                                    value_366 = 0
                                elif math.isinf(value_366):
                                    value_366 = ((1 << 64) - 1) if value_366 > 0 else 0
                                else:
                                    value_366 = int(value_366)
                                value_367 = int(value_366) & ((1 << 64) - 1)
                                if value_367 < 0 or value_367 >= len(value_364.cells):
                                    raise PortableFault(1, None)
                                value_368 = value_364.cells[value_367].get()
                                value_369 = _Cell(value_368)
                                _stmt_stack[-1].append(value_369)
                                value_370 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_369)
                                _stmt_stack[-1].append(value_370)
                                value_371 = value_362.capacity
                                try:
                                    value_362.cells.append(_Cell(value_370))
                                    value_372 = len(value_362.cells)
                                    value_362.capacity = value_371 if value_372 <= value_371 else max(value_372, max(1, value_371 * 2))
                                    if value_362.capacity != value_371:
                                        value_362.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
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
                                value_373 = local_t2p_l24179_44d3d5e99d_351
                                value_374 = value_373 + 1.0
                                local_t2p_l24179_44d3d5e99d_351 = value_374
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
            _stmt_stack.append([])
            try:
                value_375 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_375)
                if value_375 is None:
                    raise PortableFault(1, None)
                value_376 = value_375.get()
                _stmt_stack[-1].append(value_376)
                value_377 = (value_376._fields[2].get() if value_376._addressed & (1 << 2) else value_376._fields[2])
                _stmt_stack[-1].append(value_377)
                value_378 = _storage._copy_722c8d56560652(value_377, False)
                _stmt_stack[-1].append(value_378)
                value_379 = _Cell(value_378)
                _stmt_stack[-1].append(value_379)
                value_380 = _Cell("types")
                _stmt_stack[-1].append(value_380)
                value_381 = local_t2p_l24178_3b569e400d_350
                value_382 = _Cell(value_381)
                _stmt_stack[-1].append(value_382)
                value_383 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_382)
                _stmt_stack[-1].append(value_383)
                value_384 = _Cell(value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_379, value_380, value_384)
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
                value_386 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell(value_386)
                _stmt_stack[-1].append(value_387)
                value_388 = local_t2p_l24175_8274956c85_343
                value_389 = _storage._copy_722c8d56560652(value_388, False)
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_391)
                value_392 = _Cell("MenuItem.prototype.overrideProperty")
                _stmt_stack[-1].append(value_392)
                def value_393():
                    def invoke(argument0, argument1):
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_393()
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0), (state, ))
                value_394 = _roots.keep(value_393())
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_387, value_390, value_391, value_392, value_395)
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
                value_397 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_397)
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = local_t2p_l24175_8274956c85_343
                value_400 = _storage._copy_722c8d56560652(value_399, False)
                _stmt_stack[-1].append(value_400)
                value_401 = _Cell(value_400)
                _stmt_stack[-1].append(value_401)
                value_402 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_402)
                value_403 = _Cell("MenuItem.prototype.overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_403)
                def value_404():
                    def invoke(argument0, argument1):
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_404()
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea), (state, ))
                value_405 = _roots.keep(value_404())
                value_406 = _Cell(value_405)
                _stmt_stack[-1].append(value_406)
                value_407 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_398, value_401, value_402, value_403, value_406)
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
                value_408 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_408)
                value_409 = _Cell(value_408)
                _stmt_stack[-1].append(value_409)
                value_410 = local_t2p_l24175_8274956c85_343
                value_411 = _storage._copy_722c8d56560652(value_410, False)
                _stmt_stack[-1].append(value_411)
                value_412 = _Cell(value_411)
                _stmt_stack[-1].append(value_412)
                value_413 = _Cell("getDefaultRoleAccelerator")
                _stmt_stack[-1].append(value_413)
                value_414 = _Cell("MenuItem.prototype.getDefaultRoleAccelerator")
                _stmt_stack[-1].append(value_414)
                value_415 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_415)
                value_416 = _Cell(value_415)
                _stmt_stack[-1].append(value_416)
                def value_417(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_418 = capture0.get()
                        value_419 = _Cell(value_418)
                        return value_417(value_419)
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f), (state, capture0,))
                value_420 = _roots.keep(value_417(value_416))
                value_421 = _Cell(value_420)
                _stmt_stack[-1].append(value_421)
                value_422 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_409, value_412, value_413, value_414, value_421)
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
                value_423 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_423)
                value_424 = _Cell(value_423)
                _stmt_stack[-1].append(value_424)
                value_425 = local_t2p_l24175_8274956c85_343
                value_426 = _storage._copy_722c8d56560652(value_425, False)
                _stmt_stack[-1].append(value_426)
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                value_428 = _Cell("getCheckStatus")
                _stmt_stack[-1].append(value_428)
                value_429 = _Cell("MenuItem.prototype.getCheckStatus")
                _stmt_stack[-1].append(value_429)
                value_430 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_430)
                value_431 = _Cell(value_430)
                _stmt_stack[-1].append(value_431)
                def value_432(capture0):
                    def invoke(argument1, argument2):
                        return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_433 = capture0.get()
                        value_434 = _Cell(value_433)
                        return value_432(value_434)
                    return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a), (state, capture0,))
                value_435 = _roots.keep(value_432(value_431))
                value_436 = _Cell(value_435)
                _stmt_stack[-1].append(value_436)
                value_437 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_424, value_427, value_428, value_429, value_436)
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
                value_438 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuC_1994da7e5c(state)
                _stmt_stack[-1].append(value_438)
                local_t2p_l24180_251c71577b_438 = value_438
                _roots.scopes[-1].append(local_t2p_l24180_251c71577b_438)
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
                try:
                    local_t2p_l24181_2078e6e455_439 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_441 = local_t2p_l24181_2078e6e455_439
                            value_442 = local_t2p_l24180_251c71577b_438
                            if value_442 is None:
                                raise PortableFault(1, None)
                            value_443 = value_442.get()
                            value_444 = len(value_443.cells)
                            value_445 = int(value_444) & ((1 << 64) - 1)
                            value_446 = float(value_445)
                            value_447 = value_441 < value_446
                            value_448 = value_447
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_448:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_449 = local_t2p_l24180_251c71577b_438
                                    if value_449 is None:
                                        raise PortableFault(1, None)
                                    value_450 = value_449.get()
                                    value_451 = local_t2p_l24181_2078e6e455_439
                                    value_452 = value_451
                                    if math.isnan(value_452):
                                        value_452 = 0
                                    elif math.isinf(value_452):
                                        value_452 = ((1 << 64) - 1) if value_452 > 0 else 0
                                    else:
                                        value_452 = int(value_452)
                                    value_453 = int(value_452) & ((1 << 64) - 1)
                                    if value_453 < 0 or value_453 >= len(value_450.cells):
                                        raise PortableFault(1, None)
                                    value_454 = value_450.cells[value_453].get()
                                    local_t2p_l24182_c5af01e587_454 = _roots.bind(_Cell(value_454))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_456 = local_t2p_l24182_c5af01e587_454.get()
                                    _stmt_stack[-1].append(value_456)
                                    if value_456 is None:
                                        raise PortableFault(1, None)
                                    value_457 = value_456.get()
                                    _stmt_stack[-1].append(value_457)
                                    value_458 = (value_457._fields[1].get() if value_457._addressed & (1 << 1) else value_457._fields[1])
                                    value_459 = value_458 == "Menu.prototype"
                                    value_460 = value_459
                                    if value_459:
                                        value_461 = local_t2p_l24182_c5af01e587_454.get()
                                        _stmt_stack[-1].append(value_461)
                                        if value_461 is None:
                                            raise PortableFault(1, None)
                                        value_462 = value_461.get()
                                        _stmt_stack[-1].append(value_462)
                                        value_463 = (value_462._fields[3].get() if value_462._addressed & (1 << 3) else value_462._fields[3])
                                        value_460 = value_463
                                    value_464 = value_460
                                    if value_460:
                                        value_465 = local_t2p_l24182_c5af01e587_454.get()
                                        _stmt_stack[-1].append(value_465)
                                        if value_465 is None:
                                            raise PortableFault(1, None)
                                        value_466 = value_465.get()
                                        _stmt_stack[-1].append(value_466)
                                        value_467 = (value_466._fields[2].get() if value_466._addressed & (1 << 2) else value_466._fields[2])
                                        value_468 = value_467 != "constructor"
                                        value_464 = value_468
                                    if value_464:
                                        def value_469():
                                            nonlocal local_t2p_l24181_2078e6e455_439
                                            try:
                                                value_470 = local_t2p_l24182_c5af01e587_454.get()
                                                if value_470 is None:
                                                    raise PortableFault(1, None)
                                                value_471 = value_470.get()
                                                value_472 = (value_471._fields[2].get() if value_471._addressed & (1 << 2) else value_471._fields[2])
                                                local_t2p_l24183_8505d56859_472 = value_472
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_474 = local_t2p_l24163_a54093bd5b_35.get()
                                                _stmt_stack[-1].append(value_474)
                                                value_475 = _Cell(value_474)
                                                _stmt_stack[-1].append(value_475)
                                                value_476 = local_t2p_l24159_18d31c2efa_9.get()
                                                _stmt_stack[-1].append(value_476)
                                                value_477 = _storage._copy_722c8d56560652(value_476, False)
                                                _stmt_stack[-1].append(value_477)
                                                value_478 = _Cell(value_477)
                                                _stmt_stack[-1].append(value_478)
                                                value_479 = local_t2p_l24183_8505d56859_472
                                                value_480 = _Cell(value_479)
                                                _stmt_stack[-1].append(value_480)
                                                value_481 = local_t2p_l24182_c5af01e587_454.get()
                                                _stmt_stack[-1].append(value_481)
                                                if value_481 is None:
                                                    raise PortableFault(1, None)
                                                value_482 = value_481.get()
                                                _stmt_stack[-1].append(value_482)
                                                value_483 = (value_482._fields[0].get() if value_482._addressed & (1 << 0) else value_482._fields[0])
                                                value_484 = _Cell(value_483)
                                                _stmt_stack[-1].append(value_484)
                                                value_485 = local_t2p_l24163_a54093bd5b_35.get()
                                                _stmt_stack[-1].append(value_485)
                                                value_486 = _Cell(value_485)
                                                _stmt_stack[-1].append(value_486)
                                                value_487 = local_t2p_l24183_8505d56859_472
                                                value_488 = _Cell(value_487)
                                                _stmt_stack[-1].append(value_488)
                                                def value_489(capture0, capture1):
                                                    def invoke(argument2, argument3):
                                                        return unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        value_490 = capture0.get()
                                                        value_491 = _Cell(value_490)
                                                        value_492 = capture1.get()
                                                        value_493 = _Cell(value_492)
                                                        return value_489(value_491, value_493)
                                                    return _Function(unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f, invoke, clone, state._function_code(unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f), (state, capture0, capture1,))
                                                value_494 = _roots.keep(value_489(value_486, value_488))
                                                value_495 = _Cell(value_494)
                                                _stmt_stack[-1].append(value_495)
                                                value_496 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_475, value_478, value_480, value_484, value_495)
                                        value_469()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_497 = local_t2p_l24181_2078e6e455_439
                                value_498 = value_497 + 1.0
                                local_t2p_l24181_2078e6e455_439 = value_498
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_499 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_499)
                value_500 = _Cell(value_499)
                _stmt_stack[-1].append(value_500)
                value_501 = local_t2p_l24159_18d31c2efa_9.get()
                _stmt_stack[-1].append(value_501)
                value_502 = _storage._copy_722c8d56560652(value_501, False)
                _stmt_stack[-1].append(value_502)
                value_503 = _Cell(value_502)
                _stmt_stack[-1].append(value_503)
                value_504 = _Cell("_init")
                _stmt_stack[-1].append(value_504)
                value_505 = _Cell("Menu.prototype._init")
                _stmt_stack[-1].append(value_505)
                def value_506():
                    def invoke(argument0, argument1):
                        return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_506()
                    return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8), (state, ))
                value_507 = _roots.keep(value_506())
                value_508 = _Cell(value_507)
                _stmt_stack[-1].append(value_508)
                value_509 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_500, value_503, value_504, value_505, value_508)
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
                value_510 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_510)
                value_511 = _Cell(value_510)
                _stmt_stack[-1].append(value_511)
                value_512 = local_t2p_l24159_18d31c2efa_9.get()
                _stmt_stack[-1].append(value_512)
                value_513 = _storage._copy_722c8d56560652(value_512, False)
                _stmt_stack[-1].append(value_513)
                value_514 = _Cell(value_513)
                _stmt_stack[-1].append(value_514)
                value_515 = _Cell("append")
                _stmt_stack[-1].append(value_515)
                value_516 = _Cell("Menu.prototype.append")
                _stmt_stack[-1].append(value_516)
                def value_517():
                    def invoke(argument0, argument1):
                        return unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_517()
                    return _Function(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d, invoke, clone, state._function_code(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d), (state, ))
                value_518 = _roots.keep(value_517())
                value_519 = _Cell(value_518)
                _stmt_stack[-1].append(value_519)
                value_520 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_511, value_514, value_515, value_516, value_519)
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
                value_521 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_521)
                value_522 = _Cell(value_521)
                _stmt_stack[-1].append(value_522)
                value_523 = local_t2p_l24159_18d31c2efa_9.get()
                _stmt_stack[-1].append(value_523)
                value_524 = _storage._copy_722c8d56560652(value_523, False)
                _stmt_stack[-1].append(value_524)
                value_525 = _Cell(value_524)
                _stmt_stack[-1].append(value_525)
                value_526 = _Cell("insert")
                _stmt_stack[-1].append(value_526)
                value_527 = _Cell("Menu.prototype.insert")
                _stmt_stack[-1].append(value_527)
                value_528 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_528)
                value_529 = _Cell(value_528)
                _stmt_stack[-1].append(value_529)
                def value_530(capture0):
                    def invoke(argument1, argument2):
                        return unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_531 = capture0.get()
                        value_532 = _Cell(value_531)
                        return value_530(value_532)
                    return _Function(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7, invoke, clone, state._function_code(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7), (state, capture0,))
                value_533 = _roots.keep(value_530(value_529))
                value_534 = _Cell(value_533)
                _stmt_stack[-1].append(value_534)
                value_535 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_522, value_525, value_526, value_527, value_534)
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
                value_536 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_536)
                value_537 = _Cell(value_536)
                _stmt_stack[-1].append(value_537)
                value_538 = local_t2p_l24159_18d31c2efa_9.get()
                _stmt_stack[-1].append(value_538)
                value_539 = _storage._copy_722c8d56560652(value_538, False)
                _stmt_stack[-1].append(value_539)
                value_540 = _Cell(value_539)
                _stmt_stack[-1].append(value_540)
                value_541 = _Cell("getMenuItemById")
                _stmt_stack[-1].append(value_541)
                value_542 = _Cell("Menu.prototype.getMenuItemById")
                _stmt_stack[-1].append(value_542)
                def value_543():
                    def invoke(argument0, argument1):
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_543()
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7), (state, ))
                value_544 = _roots.keep(value_543())
                value_545 = _Cell(value_544)
                _stmt_stack[-1].append(value_545)
                value_546 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_537, value_540, value_541, value_542, value_545)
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
                value_547 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_547)
                value_548 = _Cell(value_547)
                _stmt_stack[-1].append(value_548)
                value_549 = local_t2p_l24159_18d31c2efa_9.get()
                _stmt_stack[-1].append(value_549)
                value_550 = _storage._copy_722c8d56560652(value_549, False)
                _stmt_stack[-1].append(value_550)
                value_551 = _Cell(value_550)
                _stmt_stack[-1].append(value_551)
                value_552 = _Cell("_menuWillShow")
                _stmt_stack[-1].append(value_552)
                value_553 = _Cell("Menu.prototype._menuWillShow")
                _stmt_stack[-1].append(value_553)
                value_554 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_554)
                value_555 = _Cell(value_554)
                _stmt_stack[-1].append(value_555)
                def value_556(capture0):
                    def invoke(argument1, argument2):
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_557 = capture0.get()
                        value_558 = _Cell(value_557)
                        return value_556(value_558)
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc), (state, capture0,))
                value_559 = _roots.keep(value_556(value_555))
                value_560 = _Cell(value_559)
                _stmt_stack[-1].append(value_560)
                value_561 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_548, value_551, value_552, value_553, value_560)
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
                value_562 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_562)
                value_563 = _Cell(value_562)
                _stmt_stack[-1].append(value_563)
                value_564 = local_t2p_l24159_18d31c2efa_9.get()
                _stmt_stack[-1].append(value_564)
                value_565 = _storage._copy_722c8d56560652(value_564, False)
                _stmt_stack[-1].append(value_565)
                value_566 = _Cell(value_565)
                _stmt_stack[-1].append(value_566)
                value_567 = _Cell("_callMenuWillShow")
                _stmt_stack[-1].append(value_567)
                value_568 = _Cell("Menu.prototype._callMenuWillShow")
                _stmt_stack[-1].append(value_568)
                def value_569():
                    def invoke(argument0, argument1):
                        return unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_569()
                    return _Function(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6, invoke, clone, state._function_code(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6), (state, ))
                value_570 = _roots.keep(value_569())
                value_571 = _Cell(value_570)
                _stmt_stack[-1].append(value_571)
                value_572 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_563, value_566, value_567, value_568, value_571)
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
                value_573 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_573)
                value_574 = _Cell(value_573)
                _stmt_stack[-1].append(value_574)
                value_575 = local_t2p_l24159_18d31c2efa_9.get()
                _stmt_stack[-1].append(value_575)
                value_576 = _storage._copy_722c8d56560652(value_575, False)
                _stmt_stack[-1].append(value_576)
                value_577 = _Cell(value_576)
                _stmt_stack[-1].append(value_577)
                value_578 = _Cell("popup")
                _stmt_stack[-1].append(value_578)
                value_579 = _Cell("Menu.prototype.popup")
                _stmt_stack[-1].append(value_579)
                value_580 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_580)
                value_581 = _Cell(value_580)
                _stmt_stack[-1].append(value_581)
                def value_582(capture0):
                    def invoke(argument1, argument2):
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_583 = capture0.get()
                        value_584 = _Cell(value_583)
                        return value_582(value_584)
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27), (state, capture0,))
                value_585 = _roots.keep(value_582(value_581))
                value_586 = _Cell(value_585)
                _stmt_stack[-1].append(value_586)
                value_587 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_574, value_577, value_578, value_579, value_586)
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
                value_588 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_588)
                value_589 = _Cell(value_588)
                _stmt_stack[-1].append(value_589)
                value_590 = local_t2p_l24159_18d31c2efa_9.get()
                _stmt_stack[-1].append(value_590)
                value_591 = _storage._copy_722c8d56560652(value_590, False)
                _stmt_stack[-1].append(value_591)
                value_592 = _Cell(value_591)
                _stmt_stack[-1].append(value_592)
                value_593 = _Cell("closePopup")
                _stmt_stack[-1].append(value_593)
                value_594 = _Cell("Menu.prototype.closePopup")
                _stmt_stack[-1].append(value_594)
                value_595 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_595)
                value_596 = _Cell(value_595)
                _stmt_stack[-1].append(value_596)
                def value_597(capture0):
                    def invoke(argument1, argument2):
                        return unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_598 = capture0.get()
                        value_599 = _Cell(value_598)
                        return value_597(value_599)
                    return _Function(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2, invoke, clone, state._function_code(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2), (state, capture0,))
                value_600 = _roots.keep(value_597(value_596))
                value_601 = _Cell(value_600)
                _stmt_stack[-1].append(value_601)
                value_602 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_589, value_592, value_593, value_594, value_601)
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
                value_603 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_603)
                value_604 = _Cell(value_603)
                _stmt_stack[-1].append(value_604)
                value_605 = local_t2p_l24159_18d31c2efa_9.get()
                _stmt_stack[-1].append(value_605)
                value_606 = _storage._copy_722c8d56560652(value_605, False)
                _stmt_stack[-1].append(value_606)
                value_607 = _Cell(value_606)
                _stmt_stack[-1].append(value_607)
                value_608 = _Cell("_executeCommand")
                _stmt_stack[-1].append(value_608)
                value_609 = _Cell("Menu.prototype._executeCommand")
                _stmt_stack[-1].append(value_609)
                value_610 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_610)
                value_611 = _Cell(value_610)
                _stmt_stack[-1].append(value_611)
                def value_612(capture0):
                    def invoke(argument1, argument2):
                        return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_613 = capture0.get()
                        value_614 = _Cell(value_613)
                        return value_612(value_614)
                    return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f), (state, capture0,))
                value_615 = _roots.keep(value_612(value_611))
                value_616 = _Cell(value_615)
                _stmt_stack[-1].append(value_616)
                value_617 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_604, value_607, value_608, value_609, value_616)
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
                with _roots.heap.scope_context:
                    try:
                        value_618 = [_Cell(item) for item in ("_isCommandIdChecked", "_isCommandIdEnabled", "_shouldCommandIdWorkWhenHidden", "_isCommandIdVisible", "_getLabelForCommandId", "_getAccessibilityLabelForCommandId", "_getSecondaryLabelForCommandId", "_getIconForCommandId", "_getAcceleratorForCommandId", "_shouldRegisterAcceleratorForCommandId", "_getSharingItemForCommandId",)]
                        value_619 = _Vector(value_618, 11)
                        local_t2p_l24184_ae48fc3617_619 = _roots.bind(_Cell(value_619))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_621 = _roots.keep(local_t2p_l24184_ae48fc3617_619)
                    value_622 = value_621
                local_t2p_l24185_ed89f456f5_622 = value_622
                _roots.scopes[-1].append(local_t2p_l24185_ed89f456f5_622)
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
                    local_t2p_l24186_aebaf48ba3_623 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_625 = local_t2p_l24186_aebaf48ba3_623
                            value_626 = local_t2p_l24185_ed89f456f5_622
                            if value_626 is None:
                                raise PortableFault(1, None)
                            value_627 = value_626.get()
                            value_628 = len(value_627.cells)
                            value_629 = int(value_628) & ((1 << 64) - 1)
                            value_630 = float(value_629)
                            value_631 = value_625 < value_630
                            value_632 = value_631
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_632:
                            break
                        try:
                            try:
                                value_633 = local_t2p_l24185_ed89f456f5_622
                                if value_633 is None:
                                    raise PortableFault(1, None)
                                value_634 = value_633.get()
                                value_635 = local_t2p_l24186_aebaf48ba3_623
                                value_636 = value_635
                                if math.isnan(value_636):
                                    value_636 = 0
                                elif math.isinf(value_636):
                                    value_636 = ((1 << 64) - 1) if value_636 > 0 else 0
                                else:
                                    value_636 = int(value_636)
                                value_637 = int(value_636) & ((1 << 64) - 1)
                                if value_637 < 0 or value_637 >= len(value_634.cells):
                                    raise PortableFault(1, None)
                                value_638 = value_634.cells[value_637].get()
                                local_t2p_l24187_42030e0831_638 = value_638
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_640 = local_t2p_l24163_a54093bd5b_35.get()
                                _stmt_stack[-1].append(value_640)
                                value_641 = _Cell(value_640)
                                _stmt_stack[-1].append(value_641)
                                value_642 = local_t2p_l24159_18d31c2efa_9.get()
                                _stmt_stack[-1].append(value_642)
                                value_643 = _storage._copy_722c8d56560652(value_642, False)
                                _stmt_stack[-1].append(value_643)
                                value_644 = _Cell(value_643)
                                _stmt_stack[-1].append(value_644)
                                value_645 = local_t2p_l24187_42030e0831_638
                                value_646 = _Cell(value_645)
                                _stmt_stack[-1].append(value_646)
                                value_647 = local_t2p_l24187_42030e0831_638
                                value_648 = "Menu.prototype." + value_647
                                value_649 = _Cell(value_648)
                                _stmt_stack[-1].append(value_649)
                                value_650 = local_t2p_l24163_a54093bd5b_35.get()
                                _stmt_stack[-1].append(value_650)
                                value_651 = _Cell(value_650)
                                _stmt_stack[-1].append(value_651)
                                value_652 = local_t2p_l24187_42030e0831_638
                                value_653 = _Cell(value_652)
                                _stmt_stack[-1].append(value_653)
                                def value_654(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_655 = capture0.get()
                                        value_656 = _Cell(value_655)
                                        value_657 = capture1.get()
                                        value_658 = _Cell(value_657)
                                        return value_654(value_656, value_658)
                                    return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94), (state, capture0, capture1,))
                                value_659 = _roots.keep(value_654(value_651, value_653))
                                value_660 = _Cell(value_659)
                                _stmt_stack[-1].append(value_660)
                                value_661 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_641, value_644, value_646, value_649, value_660)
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
                                value_662 = local_t2p_l24186_aebaf48ba3_623
                                value_663 = value_662 + 1.0
                                local_t2p_l24186_aebaf48ba3_623 = value_663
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
            _stmt_stack.append([])
            try:
                value_664 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_664)
                value_665 = _Cell(value_664)
                _stmt_stack[-1].append(value_665)
                value_666 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_666)
                if value_666 is None:
                    raise PortableFault(1, None)
                value_667 = value_666.get()
                _stmt_stack[-1].append(value_667)
                value_668 = (value_667._fields[1].get() if value_667._addressed & (1 << 1) else value_667._fields[1])
                _stmt_stack[-1].append(value_668)
                value_669 = _storage._copy_722c8d56560652(value_668, False)
                _stmt_stack[-1].append(value_669)
                value_670 = _Cell(value_669)
                _stmt_stack[-1].append(value_670)
                value_671 = _Cell("getApplicationMenu")
                _stmt_stack[-1].append(value_671)
                value_672 = _Cell("Menu.getApplicationMenu")
                _stmt_stack[-1].append(value_672)
                value_673 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_673)
                value_674 = _Cell(value_673)
                _stmt_stack[-1].append(value_674)
                def value_675(capture0):
                    def invoke(argument1, argument2):
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_676 = capture0.get()
                        value_677 = _Cell(value_676)
                        return value_675(value_677)
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35), (state, capture0,))
                value_678 = _roots.keep(value_675(value_674))
                value_679 = _Cell(value_678)
                _stmt_stack[-1].append(value_679)
                value_680 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_665, value_670, value_671, value_672, value_679)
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
                value_681 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_681)
                value_682 = _Cell(value_681)
                _stmt_stack[-1].append(value_682)
                value_683 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_683)
                if value_683 is None:
                    raise PortableFault(1, None)
                value_684 = value_683.get()
                _stmt_stack[-1].append(value_684)
                value_685 = (value_684._fields[1].get() if value_684._addressed & (1 << 1) else value_684._fields[1])
                _stmt_stack[-1].append(value_685)
                value_686 = _storage._copy_722c8d56560652(value_685, False)
                _stmt_stack[-1].append(value_686)
                value_687 = _Cell(value_686)
                _stmt_stack[-1].append(value_687)
                value_688 = _Cell("setApplicationMenu")
                _stmt_stack[-1].append(value_688)
                value_689 = _Cell("Menu.setApplicationMenu")
                _stmt_stack[-1].append(value_689)
                value_690 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_690)
                value_691 = _Cell(value_690)
                _stmt_stack[-1].append(value_691)
                def value_692(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_693 = capture0.get()
                        value_694 = _Cell(value_693)
                        return value_692(value_694)
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1), (state, capture0,))
                value_695 = _roots.keep(value_692(value_691))
                value_696 = _Cell(value_695)
                _stmt_stack[-1].append(value_696)
                value_697 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_682, value_687, value_688, value_689, value_696)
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
                value_698 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_698)
                value_699 = _Cell(value_698)
                _stmt_stack[-1].append(value_699)
                value_700 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_700)
                if value_700 is None:
                    raise PortableFault(1, None)
                value_701 = value_700.get()
                _stmt_stack[-1].append(value_701)
                value_702 = (value_701._fields[1].get() if value_701._addressed & (1 << 1) else value_701._fields[1])
                _stmt_stack[-1].append(value_702)
                value_703 = _storage._copy_722c8d56560652(value_702, False)
                _stmt_stack[-1].append(value_703)
                value_704 = _Cell(value_703)
                _stmt_stack[-1].append(value_704)
                value_705 = _Cell("buildFromTemplate")
                _stmt_stack[-1].append(value_705)
                value_706 = _Cell("Menu.buildFromTemplate")
                _stmt_stack[-1].append(value_706)
                value_707 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_707)
                value_708 = _Cell(value_707)
                _stmt_stack[-1].append(value_708)
                def value_709(capture0):
                    def invoke(argument1, argument2):
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_710 = capture0.get()
                        value_711 = _Cell(value_710)
                        return value_709(value_711)
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a), (state, capture0,))
                value_712 = _roots.keep(value_709(value_708))
                value_713 = _Cell(value_712)
                _stmt_stack[-1].append(value_713)
                value_714 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_699, value_704, value_705, value_706, value_713)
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
                value_715 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_715)
                value_716 = _Cell(value_715)
                _stmt_stack[-1].append(value_716)
                value_717 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_717)
                if value_717 is None:
                    raise PortableFault(1, None)
                value_718 = value_717.get()
                _stmt_stack[-1].append(value_718)
                value_719 = (value_718._fields[1].get() if value_718._addressed & (1 << 1) else value_718._fields[1])
                _stmt_stack[-1].append(value_719)
                value_720 = _storage._copy_722c8d56560652(value_719, False)
                _stmt_stack[-1].append(value_720)
                value_721 = _Cell(value_720)
                _stmt_stack[-1].append(value_721)
                value_722 = _Cell("sendActionToFirstResponder")
                _stmt_stack[-1].append(value_722)
                value_723 = _Cell("Menu.sendActionToFirstResponder")
                _stmt_stack[-1].append(value_723)
                value_724 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_724)
                value_725 = _Cell(value_724)
                _stmt_stack[-1].append(value_725)
                def value_726(capture0):
                    def invoke(argument1, argument2):
                        return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_727 = capture0.get()
                        value_728 = _Cell(value_727)
                        return value_726(value_728)
                    return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4), (state, capture0,))
                value_729 = _roots.keep(value_726(value_725))
                value_730 = _Cell(value_729)
                _stmt_stack[-1].append(value_730)
                value_731 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_716, value_721, value_722, value_723, value_730)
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
                value_732 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_732)
                if value_732 is None:
                    raise PortableFault(1, None)
                value_733 = value_732.get()
                _stmt_stack[-1].append(value_733)
                value_734 = (value_733._fields[1].get() if value_733._addressed & (1 << 1) else value_733._fields[1])
                _stmt_stack[-1].append(value_734)
                value_735 = _storage._copy_722c8d56560652(value_734, False)
                _stmt_stack[-1].append(value_735)
                value_736 = _Cell(value_735)
                _stmt_stack[-1].append(value_736)
                value_737 = _Cell("Menu")
                _stmt_stack[-1].append(value_737)
                value_738 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, value_737)
                _stmt_stack[-1].append(value_738)
                value_739 = _Cell(value_738)
                _stmt_stack[-1].append(value_739)
                value_740 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, value_736, value_739)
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
                value_741 = local_t2p_l24159_18d31c2efa_9.get()
                _stmt_stack[-1].append(value_741)
                value_742 = _storage._copy_722c8d56560652(value_741, False)
                _stmt_stack[-1].append(value_742)
                value_743 = _Cell(value_742)
                _stmt_stack[-1].append(value_743)
                value_744 = _Cell("Menu.prototype")
                _stmt_stack[-1].append(value_744)
                value_745 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, value_744)
                _stmt_stack[-1].append(value_745)
                value_746 = _Cell(value_745)
                _stmt_stack[-1].append(value_746)
                value_747 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, value_743, value_746)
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
                value_748 = local_t2p_l24163_a54093bd5b_35.get()
                _stmt_stack[-1].append(value_748)
                if value_748 is None:
                    raise PortableFault(1, None)
                value_749 = value_748.get()
                _stmt_stack[-1].append(value_749)
                value_750 = (value_749._fields[2].get() if value_749._addressed & (1 << 2) else value_749._fields[2])
                _stmt_stack[-1].append(value_750)
                value_751 = _storage._copy_722c8d56560652(value_750, False)
                _stmt_stack[-1].append(value_751)
                value_752 = _Cell(value_751)
                _stmt_stack[-1].append(value_752)
                value_753 = _Cell("MenuItem")
                _stmt_stack[-1].append(value_753)
                value_754 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, value_753)
                _stmt_stack[-1].append(value_754)
                value_755 = _Cell(value_754)
                _stmt_stack[-1].append(value_755)
                value_756 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, value_752, value_755)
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
                value_757 = local_t2p_l24175_8274956c85_343
                value_758 = _storage._copy_722c8d56560652(value_757, False)
                _stmt_stack[-1].append(value_758)
                value_759 = _Cell(value_758)
                _stmt_stack[-1].append(value_759)
                value_760 = _Cell("MenuItem.prototype")
                _stmt_stack[-1].append(value_760)
                value_761 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, value_760)
                _stmt_stack[-1].append(value_761)
                value_762 = _Cell(value_761)
                _stmt_stack[-1].append(value_762)
                value_763 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, value_759, value_762)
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
                value_764 = local_t2p_l24163_a54093bd5b_35.get()
                _roots.operands[0].append(value_764)
                return value_764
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3(state, local_t2p_l24241_087961f204_0, local_t2p_l24242_20e67909f3_1, local_t2p_l24243_fcc99a854c_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3 = True
    with state._heap.frame(state, (local_t2p_l24241_087961f204_0, local_t2p_l24242_20e67909f3_1, local_t2p_l24243_fcc99a854c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l24241_087961f204_0.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _storage._copy_722c8d56560652(value_4, False)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = local_t2p_l24242_20e67909f3_1.get()
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l24243_fcc99a854c_2.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _roots.keep(_Vector([value_6, value_10, value_13], 3))
                        local_t2p_l24244_6c9bedc86e_14 = _roots.bind(_Cell(value_14))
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
                    value_16 = _roots.keep(local_t2p_l24244_6c9bedc86e_14)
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11(state, local_t2p_l24314_669b088f1a_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11"
    with state._heap.frame(state, (local_t2p_l24314_669b088f1a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l24314_669b088f1a_0.get()
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l24315_422cbe0ebb_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l24315_422cbe0ebb_5)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705(state, local_t2p_l24335_27ee9ed48b_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705 = True
    with state._heap.frame(state, (local_t2p_l24335_27ee9ed48b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l24335_27ee9ed48b_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(True)
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_4, value_7], 2))
                        local_t2p_l24336_9ac4749661_8 = _roots.bind(_Cell(value_8))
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
                    value_10 = _roots.keep(local_t2p_l24336_9ac4749661_8)
                    value_11 = value_10
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5(state, local_t2p_l24356_0bd675283c_0, local_t2p_l24357_48fe18bd23_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5 = True
    with state._heap.frame(state, (local_t2p_l24356_0bd675283c_0, local_t2p_l24357_48fe18bd23_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l24356_0bd675283c_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(0.0)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l24357_48fe18bd23_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_8, value_11], 3))
                        local_t2p_l24358_013a48b665_12 = _roots.bind(_Cell(value_12))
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
                    value_14 = _roots.keep(local_t2p_l24358_013a48b665_12)
                    value_15 = value_14
                _roots.operands[0].append(value_15)
                return value_15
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd(state, local_t2p_l24374_33a84e9d0c_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd = True
    with state._heap.frame(state, (local_t2p_l24374_33a84e9d0c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l24374_33a84e9d0c_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("label")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_4, value_7], 2))
                        local_t2p_l24375_32f475af12_8 = _roots.bind(_Cell(value_8))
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
                    value_10 = _roots.keep(local_t2p_l24375_32f475af12_8)
                    value_11 = value_10
                _roots.operands[0].append(value_11)
                return value_11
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe(state, local_t2p_l24387_408227f2e7_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe"
    with state._heap.frame(state, (local_t2p_l24387_408227f2e7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l24387_408227f2e7_0.get()
                        if value_2 is None:
                            raise PortableFault(1, None)
                        value_3 = value_2.get()
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        value_5 = _Cell(value_4)
                        value_6 = _Vector([value_5], 1)
                        local_t2p_l24388_6df800f24d_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l24388_6df800f24d_6)
                    value_9 = value_8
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f(state, local_t2p_l24420_9c3420efe6_0, local_t2p_l24421_ab94656e0e_1, local_t2p_l24422_723bbf30a0_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f, unit_42844f8c6129, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f = True
    with state._heap.frame(state, (local_t2p_l24420_9c3420efe6_0, local_t2p_l24421_ab94656e0e_1, local_t2p_l24422_723bbf30a0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24420_9c3420efe6_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24421_ab94656e0e_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("role")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5(state, value_5, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9, unit_628c875e6a60, unit_6d494b0c8e2e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(1.0)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell("e=>e.checked")
                        _stmt_stack[-1].append(value_3)
                        def value_4():
                            def invoke(argument0, argument1):
                                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_4()
                            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9), (state, ))
                        value_5 = _roots.keep(value_4())
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_1, value_2, value_3, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_8], 1))
                        local_t2p_l24460_da38364827_9 = _roots.bind(_Cell(value_9))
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
                    value_11 = _roots.keep(local_t2p_l24460_da38364827_9)
                    value_12 = value_11
                _roots.operands[0].append(value_12)
                return value_12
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1(state, local_t2p_l24503_ad354878e1_0, local_t2p_l24504_7f70bc5e27_1, local_t2p_l24505_9edeeb10e7_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1, unit_51fda80c043a, unit_628c875e6a60, unit_7d7329cf44ae, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1 = True
    with state._heap.frame(state, (local_t2p_l24503_ad354878e1_0, local_t2p_l24504_7f70bc5e27_1, local_t2p_l24505_9edeeb10e7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24505_9edeeb10e7_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l24506_d05575bedf_7 = value_7
                _roots.scopes[-1].append(local_t2p_l24506_d05575bedf_7)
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
                value_9 = local_t2p_l24506_d05575bedf_7
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11)
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l24506_d05575bedf_7
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell("constructor")
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = local_t2p_l24503_ad354878e1_0.get()
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                    _stmt_stack[-1].append(value_22)
                    value_23 = _storage._copy_722c8d56560652(value_22, False)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_19, value_24)
                    value_26 = not (value_25)
                    value_13 = value_26
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("Invalid menu")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        _roots.operands[0].append(value_28)
                        return value_28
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
                value_29 = None
                try:
                    value_31 = local_t2p_l24503_ad354878e1_0.get()
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    value_30 = value_32
                except PortableFault as value_33:
                    value_29 = value_33
                    value_30 = None
                value_34 = local_t2p_l24506_d05575bedf_7
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                if value_29 is not None:
                    raise value_29
                value_30._cell(5).value = _storage._store_722c8d56560652(value_30._cell(5).value, value_35)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l24503_ad354878e1_0.get()
                _stmt_stack[-1].append(value_36)
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
                _stmt_stack[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _stmt_stack[-1].append(value_39)
                value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                _stmt_stack[-1].append(value_40)
                value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_41)
                with _roots.heap.scope_context:
                    try:
                        value_42 = _Vector([], 0)
                        local_t2p_l24507_e57b747889_42 = _roots.bind(_Cell(value_42))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l24507_e57b747889_42)
                    value_45 = value_44
                if value_40 is None:
                    raise PortableFault(1, None)
                value_46 = value_40.invoke("applicationMenuWasSet", value_41, value_45)
                _stmt_stack[-1].append(value_46)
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
                value_47 = local_t2p_l24506_d05575bedf_7
                value_48 = _storage._copy_722c8d56560652(value_47, False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49)
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l24506_d05575bedf_7
                        value_52 = _storage._copy_722c8d56560652(value_51, False)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("_callMenuWillShow")
                        _stmt_stack[-1].append(value_54)
                        def value_55():
                            def invoke():
                                return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae(state)
                            def clone():
                                return value_55()
                            return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae), (state, ))
                        value_56 = _roots.keep(value_55())
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_53, value_54, value_57)
                        _stmt_stack[-1].append(value_58)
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
                        value_59 = local_t2p_l24503_ad354878e1_0.get()
                        _stmt_stack[-1].append(value_59)
                        if value_59 is None:
                            raise PortableFault(1, None)
                        value_60 = value_59.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = (value_60._fields[4].get() if value_60._addressed & (1 << 4) else value_60._fields[4])
                        _stmt_stack[-1].append(value_61)
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l24506_d05575bedf_7
                        value_65 = _storage._copy_722c8d56560652(value_64, False)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = _Vector([], 0)
                                local_t2p_l24508_daa009e5ce_66 = _roots.bind(_Cell(value_66))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = _roots.keep(local_t2p_l24508_daa009e5ce_66)
                            value_69 = value_68
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_70 = value_63.invoke("setApplicationMenu", value_65, value_69)
                        _stmt_stack[-1].append(value_70)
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
                value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_71)
                _roots.operands[0].append(value_71)
                return value_71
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
