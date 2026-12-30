# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675 = False
def fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675(state, local_t2p_l125_dfc203f750_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675"
    global _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675, unit_014c0c98be34, unit_0b1c3bff8510, unit_232313f05355, unit_2d0000460530, unit_35b2ab2ca7b5, unit_3d0c4d3b503e, unit_42844f8c6129, unit_48c1dcfe8c6f, unit_51fda80c043a, unit_5a475095fe6b, unit_5ef36eae3f83, unit_628c875e6a60, unit_63d147cc25ef, unit_6d494b0c8e2e, unit_73e301235121, unit_7b3fe7ddb961, unit_94fcf8ebe408, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b1f6539e7382, unit_bc6881a8b4aa, unit_be57b8cdc201, unit_be9386bb7eab, unit_c2a8bed8a9b9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675:
        from pcc_electron.runtime.units.runtime_source import electron_menu_metadata_11315281d0 as unit_014c0c98be34
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_9 as unit_35b2ab2ca7b5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c import types as unit_be9386bb7eab
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675 = True
    with state._heap.frame(state, (local_t2p_l125_dfc203f750_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l125_dfc203f750_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l126_a538c967b7_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = _roots.keep(_WeakMap(state._heap))
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l126_a538c967b7_8.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde(state)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWeakMapClass_301861____85b4186871(state)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        with _roots.heap.scope_context:
                            try:
                                value_18 = _Vector([], 0)
                                local_t2p_l127_ca7e0756c7_18 = _roots.bind(_Cell(value_18))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l127_ca7e0756c7_18)
                            value_21 = value_20
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_17, value_22)
                        _stmt_stack[-1].append(value_23)
                        with _roots.heap.scope_context:
                            try:
                                value_24 = _Vector([], 0)
                                local_t2p_l128_3a025aedb1_24 = _roots.bind(_Cell(value_24))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l128_3a025aedb1_24)
                            value_27 = value_26
                        value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba(state)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _roots.keep(unit_be9386bb7eab.Type_t2p_rt_electron_menu_ts_JsElectronMenu_1_fa5054da7c(value_10, value_11, value_12, value_13, value_14, value_15, 0.0, 0.0, value_23, value_27, value_28, value_29, True))
                        local_t2p_l129_56603719a4_30 = _roots.bind(_Cell(value_30))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l129_56603719a4_30)
                    value_33 = value_32
                local_t2p_l130_57da4bd172_33 = _roots.bind(_Cell(value_33))
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuR_acefdf0e12(state)
                _stmt_stack[-1].append(value_35)
                local_t2p_l131_8161343142_35 = value_35
                _roots.scopes[-1].append(local_t2p_l131_8161343142_35)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l132_5f21fb8a24_36 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_38 = local_t2p_l132_5f21fb8a24_36
                            value_39 = local_t2p_l131_8161343142_35
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            value_41 = len(value_40.cells)
                            value_42 = int(value_41) & ((1 << 64) - 1)
                            value_43 = float(value_42)
                            value_44 = value_38 < value_43
                            value_45 = value_44
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_45:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_46 = local_t2p_l131_8161343142_35
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    value_48 = local_t2p_l132_5f21fb8a24_36
                                    value_49 = value_48
                                    if math.isnan(value_49):
                                        value_49 = 0
                                    elif math.isinf(value_49):
                                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                    else:
                                        value_49 = int(value_49)
                                    value_50 = int(value_49) & ((1 << 64) - 1)
                                    if value_50 < 0 or value_50 >= len(value_47.cells):
                                        raise PortableFault(1, None)
                                    value_51 = value_47.cells[value_50].get()
                                    local_t2p_l133_93c8fd8dd5_51 = _roots.bind(_Cell(value_51))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_53 = local_t2p_l133_93c8fd8dd5_51.get()
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                                    local_t2p_l134_a802cd0be7_55 = value_55
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l133_93c8fd8dd5_51.get()
                                    _stmt_stack[-1].append(value_57)
                                    if value_57 is None:
                                        raise PortableFault(1, None)
                                    value_58 = value_57.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = (value_58._fields[7].get() if value_58._addressed & (1 << 7) else value_58._fields[7])
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_be57b8cdc201.fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf(state, value_60, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    local_t2p_l135_096085a258_63 = _roots.bind(_Cell(value_63))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_65 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_65)
                                    local_t2p_l136_ae846fa7aa_65 = _roots.bind(_Cell(value_65))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_67 = local_t2p_l130_57da4bd172_33.get()
                                    _stmt_stack[-1].append(value_67)
                                    if value_67 is None:
                                        raise PortableFault(1, None)
                                    value_68 = value_67.get()
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = (value_68._fields[9].get() if value_68._addressed & (1 << 9) else value_68._fields[9])
                                    _stmt_stack[-1].append(value_69)
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _stmt_stack[-1].append(value_70)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_71 = local_t2p_l133_93c8fd8dd5_51.get()
                                            value_72 = local_t2p_l135_096085a258_63.get()
                                            value_73 = unit_be9386bb7eab.Type_t2p_rt_electron_menu_ts_JsMenuRoleValue__a2d5ca752c(value_71, value_72)
                                            local_t2p_l137_81d478ef98_73 = _roots.bind(_Cell(value_73))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_75 = _roots.keep(local_t2p_l137_81d478ef98_73)
                                        value_76 = value_75
                                    value_77 = value_70.capacity
                                    try:
                                        value_70.cells.append(_Cell(value_76))
                                        value_78 = len(value_70.cells)
                                        value_70.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                                        if value_70.capacity != value_77:
                                            value_70.owner = object()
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
                                    value_79 = local_t2p_l130_57da4bd172_33.get()
                                    _stmt_stack[-1].append(value_79)
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_79.get()
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = (value_80._fields[10].get() if value_80._addressed & (1 << 10) else value_80._fields[10])
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l134_a802cd0be7_55
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l136_ae846fa7aa_65.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_82, value_84, value_86)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_88 = local_t2p_l134_a802cd0be7_55
                                    value_89 = value_88 == "appmenu"
                                    value_90 = value_89
                                    if not value_89:
                                        value_91 = local_t2p_l134_a802cd0be7_55
                                        value_92 = value_91 == "about"
                                        value_90 = value_92
                                    value_93 = value_90
                                    if not value_90:
                                        value_94 = local_t2p_l134_a802cd0be7_55
                                        value_95 = value_94 == "hide"
                                        value_93 = value_95
                                    value_96 = value_93
                                    if not value_93:
                                        value_97 = local_t2p_l134_a802cd0be7_55
                                        value_98 = value_97 == "quit"
                                        value_96 = value_98
                                    if value_96:
                                        def value_99():
                                            nonlocal local_t2p_l132_5f21fb8a24_36, local_t2p_l134_a802cd0be7_55
                                            with _roots.heap.statement_context:
                                                value_100 = local_t2p_l136_ae846fa7aa_65.get()
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = _Cell(value_100)
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell("label")
                                                _stmt_stack[-1].append(value_102)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_103 = _Cell("get")
                                                        value_104 = _Cell("enumerable")
                                                        value_105 = _Cell("configurable")
                                                        value_106 = _Vector([value_103, value_104, value_105], 3)
                                                        local_t2p_l138_ca7e7b6362_106 = _roots.bind(_Cell(value_106))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_108 = _roots.keep(local_t2p_l138_ca7e7b6362_106)
                                                    value_109 = value_108
                                                value_110 = _Cell(value_109)
                                                _stmt_stack[-1].append(value_110)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_111 = _Cell("get label")
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = local_t2p_l134_a802cd0be7_55
                                                        value_114 = _Cell(value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_roleLabelText_49_1a94c21975(state, value_114)
                                                        value_116 = _Cell(value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = local_t2p_l130_57da4bd172_33.get()
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = _Cell(value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = local_t2p_l134_a802cd0be7_55
                                                        value_120 = _Cell(value_119)
                                                        _stmt_stack[-1].append(value_120)
                                                        def value_121(capture0, capture1):
                                                            def invoke(argument2, argument3):
                                                                return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                value_122 = capture0.get()
                                                                value_123 = _Cell(value_122)
                                                                value_124 = capture1.get()
                                                                value_125 = _Cell(value_124)
                                                                return value_121(value_123, value_125)
                                                            return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376), (state, capture0, capture1,))
                                                        value_126 = _roots.keep(value_121(value_118, value_120))
                                                        value_127 = _Cell(value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_111, value_112, value_116, value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = _Cell(value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = _Cell(True)
                                                        _stmt_stack[-1].append(value_130)
                                                        value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = _Cell(value_131)
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = _Cell(True)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _Cell(value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = _roots.keep(_Vector([value_129, value_132, value_135], 3))
                                                        local_t2p_l139_5521bc3a57_136 = _roots.bind(_Cell(value_136))
                                                    value_138 = _roots.keep(local_t2p_l139_5521bc3a57_136)
                                                    value_139 = value_138
                                                value_140 = _Cell(value_139)
                                                _stmt_stack[-1].append(value_140)
                                                value_141 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_110, value_140)
                                                _stmt_stack[-1].append(value_141)
                                                value_142 = _Cell(value_141)
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_101, value_102, value_142)
                                        value_99()
                                    else:
                                        def value_144():
                                            nonlocal local_t2p_l132_5f21fb8a24_36, local_t2p_l134_a802cd0be7_55
                                            _stmt_stack.append([])
                                            try:
                                                value_145 = local_t2p_l136_ae846fa7aa_65.get()
                                                _stmt_stack[-1].append(value_145)
                                                value_146 = _Cell(value_145)
                                                _stmt_stack[-1].append(value_146)
                                                value_147 = _Cell("label")
                                                _stmt_stack[-1].append(value_147)
                                                value_148 = local_t2p_l133_93c8fd8dd5_51.get()
                                                _stmt_stack[-1].append(value_148)
                                                if value_148 is None:
                                                    raise PortableFault(1, None)
                                                value_149 = value_148.get()
                                                _stmt_stack[-1].append(value_149)
                                                value_150 = (value_149._fields[1].get() if value_149._addressed & (1 << 1) else value_149._fields[1])
                                                value_151 = _Cell(value_150)
                                                _stmt_stack[-1].append(value_151)
                                                value_152 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_151)
                                                _stmt_stack[-1].append(value_152)
                                                value_153 = _Cell(value_152)
                                                _stmt_stack[-1].append(value_153)
                                                value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_146, value_147, value_153)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_144()
                                _stmt_stack.append([])
                                try:
                                    value_155 = local_t2p_l133_93c8fd8dd5_51.get()
                                    _stmt_stack[-1].append(value_155)
                                    if value_155 is None:
                                        raise PortableFault(1, None)
                                    value_156 = value_155.get()
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = (value_156._fields[3].get() if value_156._addressed & (1 << 3) else value_156._fields[3])
                                    if value_157:
                                        def value_158():
                                            nonlocal local_t2p_l132_5f21fb8a24_36, local_t2p_l134_a802cd0be7_55
                                            _stmt_stack.append([])
                                            try:
                                                value_159 = local_t2p_l136_ae846fa7aa_65.get()
                                                _stmt_stack[-1].append(value_159)
                                                value_160 = _Cell(value_159)
                                                _stmt_stack[-1].append(value_160)
                                                value_161 = _Cell("accelerator")
                                                _stmt_stack[-1].append(value_161)
                                                value_162 = local_t2p_l133_93c8fd8dd5_51.get()
                                                _stmt_stack[-1].append(value_162)
                                                if value_162 is None:
                                                    raise PortableFault(1, None)
                                                value_163 = value_162.get()
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = (value_163._fields[4].get() if value_163._addressed & (1 << 4) else value_163._fields[4])
                                                value_165 = _Cell(value_164)
                                                _stmt_stack[-1].append(value_165)
                                                value_166 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_165)
                                                _stmt_stack[-1].append(value_166)
                                                value_167 = _Cell(value_166)
                                                _stmt_stack[-1].append(value_167)
                                                value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_160, value_161, value_167)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_158()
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
                                    value_169 = local_t2p_l133_93c8fd8dd5_51.get()
                                    _stmt_stack[-1].append(value_169)
                                    if value_169 is None:
                                        raise PortableFault(1, None)
                                    value_170 = value_169.get()
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = (value_170._fields[5].get() if value_170._addressed & (1 << 5) else value_170._fields[5])
                                    value_172 = not (value_171)
                                    if value_172:
                                        def value_173():
                                            nonlocal local_t2p_l132_5f21fb8a24_36, local_t2p_l134_a802cd0be7_55
                                            _stmt_stack.append([])
                                            try:
                                                value_174 = local_t2p_l136_ae846fa7aa_65.get()
                                                _stmt_stack[-1].append(value_174)
                                                value_175 = _Cell(value_174)
                                                _stmt_stack[-1].append(value_175)
                                                value_176 = _Cell("registerAccelerator")
                                                _stmt_stack[-1].append(value_176)
                                                value_177 = _Cell(False)
                                                _stmt_stack[-1].append(value_177)
                                                value_178 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_177)
                                                _stmt_stack[-1].append(value_178)
                                                value_179 = _Cell(value_178)
                                                _stmt_stack[-1].append(value_179)
                                                value_180 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_175, value_176, value_179)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_173()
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
                                    value_181 = local_t2p_l135_096085a258_63.get()
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = value_181.tag
                                    value_183 = value_182 != 1
                                    if value_183:
                                        def value_184():
                                            nonlocal local_t2p_l132_5f21fb8a24_36, local_t2p_l134_a802cd0be7_55
                                            _stmt_stack.append([])
                                            try:
                                                value_185 = local_t2p_l136_ae846fa7aa_65.get()
                                                _stmt_stack[-1].append(value_185)
                                                value_186 = _Cell(value_185)
                                                _stmt_stack[-1].append(value_186)
                                                value_187 = _Cell("submenu")
                                                _stmt_stack[-1].append(value_187)
                                                value_188 = local_t2p_l135_096085a258_63.get()
                                                _stmt_stack[-1].append(value_188)
                                                value_189 = _Cell(value_188)
                                                _stmt_stack[-1].append(value_189)
                                                value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_186, value_187, value_189)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_184()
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
                                    value_191 = local_t2p_l134_a802cd0be7_55
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = _Cell(value_193)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197(state, value_194)
                                    if value_195:
                                        def value_196():
                                            nonlocal local_t2p_l132_5f21fb8a24_36, local_t2p_l134_a802cd0be7_55
                                            _stmt_stack.append([])
                                            try:
                                                value_197 = local_t2p_l136_ae846fa7aa_65.get()
                                                _stmt_stack[-1].append(value_197)
                                                value_198 = _Cell(value_197)
                                                _stmt_stack[-1].append(value_198)
                                                value_199 = _Cell("nonNativeMacOSRole")
                                                _stmt_stack[-1].append(value_199)
                                                value_200 = _Cell(True)
                                                _stmt_stack[-1].append(value_200)
                                                value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_200)
                                                _stmt_stack[-1].append(value_201)
                                                value_202 = _Cell(value_201)
                                                _stmt_stack[-1].append(value_202)
                                                value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_198, value_199, value_202)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_196()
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
                                    value_204 = local_t2p_l133_93c8fd8dd5_51.get()
                                    _stmt_stack[-1].append(value_204)
                                    if value_204 is None:
                                        raise PortableFault(1, None)
                                    value_205 = value_204.get()
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = (value_205._fields[6].get() if value_205._addressed & (1 << 6) else value_205._fields[6])
                                    if value_206:
                                        def value_207():
                                            nonlocal local_t2p_l132_5f21fb8a24_36, local_t2p_l134_a802cd0be7_55
                                            with _roots.heap.statement_context:
                                                value_208 = local_t2p_l136_ae846fa7aa_65.get()
                                                _stmt_stack[-1].append(value_208)
                                                value_209 = _Cell(value_208)
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = _Cell("checked")
                                                _stmt_stack[-1].append(value_210)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_211 = _Cell("get")
                                                        value_212 = _Cell("enumerable")
                                                        value_213 = _Cell("configurable")
                                                        value_214 = _Vector([value_211, value_212, value_213], 3)
                                                        local_t2p_l140_e536a2cffc_214 = _roots.bind(_Cell(value_214))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_216 = _roots.keep(local_t2p_l140_e536a2cffc_214)
                                                    value_217 = value_216
                                                value_218 = _Cell(value_217)
                                                _stmt_stack[-1].append(value_218)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_219 = _Cell("get checked")
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = _Cell("get checked(){const e=o.webContents.getFocusedWebContents();return(e?e.session:o.session.defaultSession).spellCheckerEnabled}")
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = local_t2p_l130_57da4bd172_33.get()
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = _Cell(value_222)
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = local_t2p_l134_a802cd0be7_55
                                                        value_225 = _Cell(value_224)
                                                        _stmt_stack[-1].append(value_225)
                                                        def value_226(capture0, capture1):
                                                            def invoke(argument2, argument3):
                                                                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                value_227 = capture0.get()
                                                                value_228 = _Cell(value_227)
                                                                value_229 = capture1.get()
                                                                value_230 = _Cell(value_229)
                                                                return value_226(value_228, value_230)
                                                            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6), (state, capture0, capture1,))
                                                        value_231 = _roots.keep(value_226(value_223, value_225))
                                                        value_232 = _Cell(value_231)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_219, value_220, value_221, value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = _Cell(value_233)
                                                        _stmt_stack[-1].append(value_234)
                                                        value_235 = _Cell(True)
                                                        _stmt_stack[-1].append(value_235)
                                                        value_236 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_235)
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = _Cell(value_236)
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = _Cell(True)
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_238)
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = _Cell(value_239)
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = _roots.keep(_Vector([value_234, value_237, value_240], 3))
                                                        local_t2p_l141_870182163f_241 = _roots.bind(_Cell(value_241))
                                                    value_243 = _roots.keep(local_t2p_l141_870182163f_241)
                                                    value_244 = value_243
                                                value_245 = _Cell(value_244)
                                                _stmt_stack[-1].append(value_245)
                                                value_246 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_218, value_245)
                                                _stmt_stack[-1].append(value_246)
                                                value_247 = _Cell(value_246)
                                                _stmt_stack[-1].append(value_247)
                                                value_248 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_209, value_210, value_247)
                                        value_207()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_249 = local_t2p_l132_5f21fb8a24_36
                                value_250 = value_249 + 1.0
                                local_t2p_l132_5f21fb8a24_36 = value_250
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
                value_251 = None
                try:
                    value_253 = local_t2p_l130_57da4bd172_33.get()
                    _stmt_stack[-1].append(value_253)
                    if value_253 is None:
                        raise PortableFault(1, None)
                    value_254 = value_253.get()
                    _stmt_stack[-1].append(value_254)
                    value_252 = value_254
                except PortableFault as value_255:
                    value_251 = value_255
                    value_252 = None
                value_256 = _Cell("Menu")
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell(0.0)
                _stmt_stack[-1].append(value_257)
                value_258 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                def value_260(capture0):
                    def invoke(argument1, argument2):
                        return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_261 = capture0.get()
                        value_262 = _Cell(value_261)
                        return value_260(value_262)
                    return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0), (state, capture0,))
                value_263 = _roots.keep(value_260(value_259))
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                def value_267(capture0):
                    def invoke(argument1, argument2):
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_268 = capture0.get()
                        value_269 = _Cell(value_268)
                        return value_267(value_269)
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9), (state, capture0,))
                value_270 = _roots.keep(value_267(value_266))
                value_271 = _Cell(value_270)
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell("function Menu() { [native code] }")
                _stmt_stack[-1].append(value_272)
                value_273 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSourceHostFunction_8437_76287ef64f(state, value_256, value_257, value_264, value_271, value_272)
                _stmt_stack[-1].append(value_273)
                if value_251 is not None:
                    raise value_251
                value_252._cell(1).value = value_273
            except (_Return, _Thrown) as _stmt_error:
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
                value_274 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_274)
                if value_274 is None:
                    raise PortableFault(1, None)
                value_275 = value_274.get()
                _stmt_stack[-1].append(value_275)
                value_276 = (value_275._fields[1].get() if value_275._addressed & (1 << 1) else value_275._fields[1])
                _stmt_stack[-1].append(value_276)
                value_277 = value_276.tag
                value_278 = value_277 == 7
                if value_278:
                    _stmt_stack.append([])
                    try:
                        value_279 = local_t2p_l130_57da4bd172_33.get()
                        _stmt_stack[-1].append(value_279)
                        if value_279 is None:
                            raise PortableFault(1, None)
                        value_280 = value_279.get()
                        _stmt_stack[-1].append(value_280)
                        value_281 = (value_280._fields[1].get() if value_280._addressed & (1 << 1) else value_280._fields[1])
                        _stmt_stack[-1].append(value_281)
                        if value_281.tag != 7:
                            raise PortableFault(1, None)
                        value_282 = value_281._read(0)
                        _stmt_stack[-1].append(value_282)
                        value_283 = _Cell(value_282)
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell("prototype")
                        _stmt_stack[-1].append(value_284)
                        value_285 = local_t2p_l126_a538c967b7_8.get()
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell(False)
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(True)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell(False)
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_283, value_284, value_286, value_287, value_288, value_289)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_291 = local_t2p_l126_a538c967b7_8.get()
                _stmt_stack[-1].append(value_291)
                value_292 = value_291.tag
                value_293 = value_292 == 7
                if value_293:
                    _stmt_stack.append([])
                    try:
                        value_294 = local_t2p_l126_a538c967b7_8.get()
                        _stmt_stack[-1].append(value_294)
                        if value_294.tag != 7:
                            raise PortableFault(1, None)
                        value_295 = value_294._read(0)
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell("constructor")
                        _stmt_stack[-1].append(value_297)
                        value_298 = local_t2p_l130_57da4bd172_33.get()
                        _stmt_stack[-1].append(value_298)
                        if value_298 is None:
                            raise PortableFault(1, None)
                        value_299 = value_298.get()
                        _stmt_stack[-1].append(value_299)
                        value_300 = (value_299._fields[1].get() if value_299._addressed & (1 << 1) else value_299._fields[1])
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell(False)
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(True)
                        _stmt_stack[-1].append(value_303)
                        value_304 = _Cell(True)
                        _stmt_stack[-1].append(value_304)
                        value_305 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_296, value_297, value_301, value_302, value_303, value_304)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_306 = None
                try:
                    value_308 = local_t2p_l130_57da4bd172_33.get()
                    _stmt_stack[-1].append(value_308)
                    if value_308 is None:
                        raise PortableFault(1, None)
                    value_309 = value_308.get()
                    _stmt_stack[-1].append(value_309)
                    value_307 = value_309
                except PortableFault as value_310:
                    value_306 = value_310
                    value_307 = None
                value_311 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell("MenuItem")
                _stmt_stack[-1].append(value_313)
                value_314 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                def value_316(capture0):
                    def invoke(argument1, argument2):
                        return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_317 = capture0.get()
                        value_318 = _Cell(value_317)
                        return value_316(value_318)
                    return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849), (state, capture0,))
                value_319 = _roots.keep(value_316(value_315))
                value_320 = _Cell(value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a(state, value_312, value_313, value_320)
                _stmt_stack[-1].append(value_321)
                if value_306 is not None:
                    raise value_306
                value_307._cell(2).value = value_321
            except (_Return, _Thrown) as _stmt_error:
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
                value_322 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_322)
                if value_322 is None:
                    raise PortableFault(1, None)
                value_323 = value_322.get()
                _stmt_stack[-1].append(value_323)
                value_324 = (value_323._fields[2].get() if value_323._addressed & (1 << 2) else value_323._fields[2])
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell(value_324)
                _stmt_stack[-1].append(value_325)
                value_326 = _Cell("prototype")
                _stmt_stack[-1].append(value_326)
                value_327 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_325, value_326)
                _stmt_stack[-1].append(value_327)
                local_t2p_l142_7614050236_327 = value_327
                _roots.scopes[-1].append(local_t2p_l142_7614050236_327)
            except (_Return, _Thrown) as _stmt_error:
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
                value_329 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuT_dfeb4dd15d(state)
                _stmt_stack[-1].append(value_329)
                local_t2p_l143_6d81c35155_329 = value_329
                _roots.scopes[-1].append(local_t2p_l143_6d81c35155_329)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_331 = _Vector([], 0)
                        local_t2p_l144_afba9a0f90_331 = _roots.bind(_Cell(value_331))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_333 = _roots.keep(local_t2p_l144_afba9a0f90_331)
                    value_334 = value_333
                local_t2p_l145_0cd52f4c23_334 = value_334
                _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_334)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l146_e0c98ecf34_335 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_337 = local_t2p_l146_e0c98ecf34_335
                            value_338 = local_t2p_l143_6d81c35155_329
                            if value_338 is None:
                                raise PortableFault(1, None)
                            value_339 = value_338.get()
                            value_340 = len(value_339.cells)
                            value_341 = int(value_340) & ((1 << 64) - 1)
                            value_342 = float(value_341)
                            value_343 = value_337 < value_342
                            value_344 = value_343
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_344:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_345 = local_t2p_l145_0cd52f4c23_334
                                if value_345 is None:
                                    raise PortableFault(1, None)
                                value_346 = value_345.get()
                                _stmt_stack[-1].append(value_346)
                                value_347 = local_t2p_l143_6d81c35155_329
                                if value_347 is None:
                                    raise PortableFault(1, None)
                                value_348 = value_347.get()
                                _stmt_stack[-1].append(value_348)
                                value_349 = local_t2p_l146_e0c98ecf34_335
                                value_350 = value_349
                                if math.isnan(value_350):
                                    value_350 = 0
                                elif math.isinf(value_350):
                                    value_350 = ((1 << 64) - 1) if value_350 > 0 else 0
                                else:
                                    value_350 = int(value_350)
                                value_351 = int(value_350) & ((1 << 64) - 1)
                                if value_351 < 0 or value_351 >= len(value_348.cells):
                                    raise PortableFault(1, None)
                                value_352 = value_348.cells[value_351].get()
                                value_353 = _Cell(value_352)
                                _stmt_stack[-1].append(value_353)
                                value_354 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_353)
                                _stmt_stack[-1].append(value_354)
                                value_355 = value_346.capacity
                                try:
                                    value_346.cells.append(_Cell(value_354))
                                    value_356 = len(value_346.cells)
                                    value_346.capacity = value_355 if value_356 <= value_355 else max(value_356, max(1, value_355 * 2))
                                    if value_346.capacity != value_355:
                                        value_346.owner = object()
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
                                value_357 = local_t2p_l146_e0c98ecf34_335
                                value_358 = value_357 + 1.0
                                local_t2p_l146_e0c98ecf34_335 = value_358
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
                value_359 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_359)
                if value_359 is None:
                    raise PortableFault(1, None)
                value_360 = value_359.get()
                _stmt_stack[-1].append(value_360)
                value_361 = (value_360._fields[2].get() if value_360._addressed & (1 << 2) else value_360._fields[2])
                _stmt_stack[-1].append(value_361)
                value_362 = _Cell(value_361)
                _stmt_stack[-1].append(value_362)
                value_363 = _Cell("types")
                _stmt_stack[-1].append(value_363)
                value_364 = local_t2p_l145_0cd52f4c23_334
                value_365 = _Cell(value_364)
                _stmt_stack[-1].append(value_365)
                value_366 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_365)
                _stmt_stack[-1].append(value_366)
                value_367 = _Cell(value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_362, value_363, value_367)
            except (_Return, _Thrown) as _stmt_error:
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
                value_369 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_369)
                value_370 = _Cell(value_369)
                _stmt_stack[-1].append(value_370)
                value_371 = local_t2p_l142_7614050236_327
                value_372 = _Cell(value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_373)
                value_374 = _Cell("MenuItem.prototype.overrideProperty")
                _stmt_stack[-1].append(value_374)
                def value_375():
                    def invoke(argument0, argument1):
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_375()
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0), (state, ))
                value_376 = _roots.keep(value_375())
                value_377 = _Cell(value_376)
                _stmt_stack[-1].append(value_377)
                value_378 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_370, value_372, value_373, value_374, value_377)
            except (_Return, _Thrown) as _stmt_error:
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
                value_379 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_379)
                value_380 = _Cell(value_379)
                _stmt_stack[-1].append(value_380)
                value_381 = local_t2p_l142_7614050236_327
                value_382 = _Cell(value_381)
                _stmt_stack[-1].append(value_382)
                value_383 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_383)
                value_384 = _Cell("MenuItem.prototype.overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_384)
                def value_385():
                    def invoke(argument0, argument1):
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_385()
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea), (state, ))
                value_386 = _roots.keep(value_385())
                value_387 = _Cell(value_386)
                _stmt_stack[-1].append(value_387)
                value_388 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_380, value_382, value_383, value_384, value_387)
            except (_Return, _Thrown) as _stmt_error:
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
                value_389 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = local_t2p_l142_7614050236_327
                value_392 = _Cell(value_391)
                _stmt_stack[-1].append(value_392)
                value_393 = _Cell("getDefaultRoleAccelerator")
                _stmt_stack[-1].append(value_393)
                value_394 = _Cell("MenuItem.prototype.getDefaultRoleAccelerator")
                _stmt_stack[-1].append(value_394)
                value_395 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_395)
                value_396 = _Cell(value_395)
                _stmt_stack[-1].append(value_396)
                def value_397(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_398 = capture0.get()
                        value_399 = _Cell(value_398)
                        return value_397(value_399)
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f), (state, capture0,))
                value_400 = _roots.keep(value_397(value_396))
                value_401 = _Cell(value_400)
                _stmt_stack[-1].append(value_401)
                value_402 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_390, value_392, value_393, value_394, value_401)
            except (_Return, _Thrown) as _stmt_error:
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
                value_403 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_403)
                value_404 = _Cell(value_403)
                _stmt_stack[-1].append(value_404)
                value_405 = local_t2p_l142_7614050236_327
                value_406 = _Cell(value_405)
                _stmt_stack[-1].append(value_406)
                value_407 = _Cell("getCheckStatus")
                _stmt_stack[-1].append(value_407)
                value_408 = _Cell("MenuItem.prototype.getCheckStatus")
                _stmt_stack[-1].append(value_408)
                value_409 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_409)
                value_410 = _Cell(value_409)
                _stmt_stack[-1].append(value_410)
                def value_411(capture0):
                    def invoke(argument1, argument2):
                        return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_412 = capture0.get()
                        value_413 = _Cell(value_412)
                        return value_411(value_413)
                    return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a), (state, capture0,))
                value_414 = _roots.keep(value_411(value_410))
                value_415 = _Cell(value_414)
                _stmt_stack[-1].append(value_415)
                value_416 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_404, value_406, value_407, value_408, value_415)
            except (_Return, _Thrown) as _stmt_error:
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
                value_417 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuC_1994da7e5c(state)
                _stmt_stack[-1].append(value_417)
                local_t2p_l147_f90dc91665_417 = value_417
                _roots.scopes[-1].append(local_t2p_l147_f90dc91665_417)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l148_6d4368a803_418 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_420 = local_t2p_l148_6d4368a803_418
                            value_421 = local_t2p_l147_f90dc91665_417
                            if value_421 is None:
                                raise PortableFault(1, None)
                            value_422 = value_421.get()
                            value_423 = len(value_422.cells)
                            value_424 = int(value_423) & ((1 << 64) - 1)
                            value_425 = float(value_424)
                            value_426 = value_420 < value_425
                            value_427 = value_426
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_427:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_428 = local_t2p_l147_f90dc91665_417
                                    if value_428 is None:
                                        raise PortableFault(1, None)
                                    value_429 = value_428.get()
                                    value_430 = local_t2p_l148_6d4368a803_418
                                    value_431 = value_430
                                    if math.isnan(value_431):
                                        value_431 = 0
                                    elif math.isinf(value_431):
                                        value_431 = ((1 << 64) - 1) if value_431 > 0 else 0
                                    else:
                                        value_431 = int(value_431)
                                    value_432 = int(value_431) & ((1 << 64) - 1)
                                    if value_432 < 0 or value_432 >= len(value_429.cells):
                                        raise PortableFault(1, None)
                                    value_433 = value_429.cells[value_432].get()
                                    local_t2p_l149_a3697c3e83_433 = _roots.bind(_Cell(value_433))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_435 = local_t2p_l149_a3697c3e83_433.get()
                                    _stmt_stack[-1].append(value_435)
                                    if value_435 is None:
                                        raise PortableFault(1, None)
                                    value_436 = value_435.get()
                                    _stmt_stack[-1].append(value_436)
                                    value_437 = (value_436._fields[1].get() if value_436._addressed & (1 << 1) else value_436._fields[1])
                                    value_438 = value_437 == "Menu.prototype"
                                    value_439 = value_438
                                    if value_438:
                                        value_440 = local_t2p_l149_a3697c3e83_433.get()
                                        _stmt_stack[-1].append(value_440)
                                        if value_440 is None:
                                            raise PortableFault(1, None)
                                        value_441 = value_440.get()
                                        _stmt_stack[-1].append(value_441)
                                        value_442 = (value_441._fields[3].get() if value_441._addressed & (1 << 3) else value_441._fields[3])
                                        value_439 = value_442
                                    value_443 = value_439
                                    if value_439:
                                        value_444 = local_t2p_l149_a3697c3e83_433.get()
                                        _stmt_stack[-1].append(value_444)
                                        if value_444 is None:
                                            raise PortableFault(1, None)
                                        value_445 = value_444.get()
                                        _stmt_stack[-1].append(value_445)
                                        value_446 = (value_445._fields[2].get() if value_445._addressed & (1 << 2) else value_445._fields[2])
                                        value_447 = value_446 != "constructor"
                                        value_443 = value_447
                                    if value_443:
                                        def value_448():
                                            nonlocal local_t2p_l148_6d4368a803_418
                                            try:
                                                value_449 = local_t2p_l149_a3697c3e83_433.get()
                                                if value_449 is None:
                                                    raise PortableFault(1, None)
                                                value_450 = value_449.get()
                                                value_451 = (value_450._fields[2].get() if value_450._addressed & (1 << 2) else value_450._fields[2])
                                                local_t2p_l150_e87f8ce08f_451 = value_451
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_453 = local_t2p_l130_57da4bd172_33.get()
                                                _stmt_stack[-1].append(value_453)
                                                value_454 = _Cell(value_453)
                                                _stmt_stack[-1].append(value_454)
                                                value_455 = local_t2p_l126_a538c967b7_8.get()
                                                _stmt_stack[-1].append(value_455)
                                                value_456 = _Cell(value_455)
                                                _stmt_stack[-1].append(value_456)
                                                value_457 = local_t2p_l150_e87f8ce08f_451
                                                value_458 = _Cell(value_457)
                                                _stmt_stack[-1].append(value_458)
                                                value_459 = local_t2p_l149_a3697c3e83_433.get()
                                                _stmt_stack[-1].append(value_459)
                                                if value_459 is None:
                                                    raise PortableFault(1, None)
                                                value_460 = value_459.get()
                                                _stmt_stack[-1].append(value_460)
                                                value_461 = (value_460._fields[0].get() if value_460._addressed & (1 << 0) else value_460._fields[0])
                                                value_462 = _Cell(value_461)
                                                _stmt_stack[-1].append(value_462)
                                                value_463 = local_t2p_l130_57da4bd172_33.get()
                                                _stmt_stack[-1].append(value_463)
                                                value_464 = _Cell(value_463)
                                                _stmt_stack[-1].append(value_464)
                                                value_465 = local_t2p_l150_e87f8ce08f_451
                                                value_466 = _Cell(value_465)
                                                _stmt_stack[-1].append(value_466)
                                                def value_467(capture0, capture1):
                                                    def invoke(argument2, argument3):
                                                        return unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        value_468 = capture0.get()
                                                        value_469 = _Cell(value_468)
                                                        value_470 = capture1.get()
                                                        value_471 = _Cell(value_470)
                                                        return value_467(value_469, value_471)
                                                    return _Function(unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f, invoke, clone, state._function_code(unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f), (state, capture0, capture1,))
                                                value_472 = _roots.keep(value_467(value_464, value_466))
                                                value_473 = _Cell(value_472)
                                                _stmt_stack[-1].append(value_473)
                                                value_474 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_454, value_456, value_458, value_462, value_473)
                                        value_448()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_475 = local_t2p_l148_6d4368a803_418
                                value_476 = value_475 + 1.0
                                local_t2p_l148_6d4368a803_418 = value_476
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
                value_477 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_477)
                value_478 = _Cell(value_477)
                _stmt_stack[-1].append(value_478)
                value_479 = local_t2p_l126_a538c967b7_8.get()
                _stmt_stack[-1].append(value_479)
                value_480 = _Cell(value_479)
                _stmt_stack[-1].append(value_480)
                value_481 = _Cell("_init")
                _stmt_stack[-1].append(value_481)
                value_482 = _Cell("Menu.prototype._init")
                _stmt_stack[-1].append(value_482)
                def value_483():
                    def invoke(argument0, argument1):
                        return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_483()
                    return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8), (state, ))
                value_484 = _roots.keep(value_483())
                value_485 = _Cell(value_484)
                _stmt_stack[-1].append(value_485)
                value_486 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_478, value_480, value_481, value_482, value_485)
            except (_Return, _Thrown) as _stmt_error:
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
                value_487 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_487)
                value_488 = _Cell(value_487)
                _stmt_stack[-1].append(value_488)
                value_489 = local_t2p_l126_a538c967b7_8.get()
                _stmt_stack[-1].append(value_489)
                value_490 = _Cell(value_489)
                _stmt_stack[-1].append(value_490)
                value_491 = _Cell("append")
                _stmt_stack[-1].append(value_491)
                value_492 = _Cell("Menu.prototype.append")
                _stmt_stack[-1].append(value_492)
                def value_493():
                    def invoke(argument0, argument1):
                        return unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_493()
                    return _Function(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d, invoke, clone, state._function_code(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d), (state, ))
                value_494 = _roots.keep(value_493())
                value_495 = _Cell(value_494)
                _stmt_stack[-1].append(value_495)
                value_496 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_488, value_490, value_491, value_492, value_495)
            except (_Return, _Thrown) as _stmt_error:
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
                value_497 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_497)
                value_498 = _Cell(value_497)
                _stmt_stack[-1].append(value_498)
                value_499 = local_t2p_l126_a538c967b7_8.get()
                _stmt_stack[-1].append(value_499)
                value_500 = _Cell(value_499)
                _stmt_stack[-1].append(value_500)
                value_501 = _Cell("insert")
                _stmt_stack[-1].append(value_501)
                value_502 = _Cell("Menu.prototype.insert")
                _stmt_stack[-1].append(value_502)
                value_503 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_503)
                value_504 = _Cell(value_503)
                _stmt_stack[-1].append(value_504)
                def value_505(capture0):
                    def invoke(argument1, argument2):
                        return unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_506 = capture0.get()
                        value_507 = _Cell(value_506)
                        return value_505(value_507)
                    return _Function(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7, invoke, clone, state._function_code(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7), (state, capture0,))
                value_508 = _roots.keep(value_505(value_504))
                value_509 = _Cell(value_508)
                _stmt_stack[-1].append(value_509)
                value_510 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_498, value_500, value_501, value_502, value_509)
            except (_Return, _Thrown) as _stmt_error:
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
                value_511 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_511)
                value_512 = _Cell(value_511)
                _stmt_stack[-1].append(value_512)
                value_513 = local_t2p_l126_a538c967b7_8.get()
                _stmt_stack[-1].append(value_513)
                value_514 = _Cell(value_513)
                _stmt_stack[-1].append(value_514)
                value_515 = _Cell("getMenuItemById")
                _stmt_stack[-1].append(value_515)
                value_516 = _Cell("Menu.prototype.getMenuItemById")
                _stmt_stack[-1].append(value_516)
                def value_517():
                    def invoke(argument0, argument1):
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_517()
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7), (state, ))
                value_518 = _roots.keep(value_517())
                value_519 = _Cell(value_518)
                _stmt_stack[-1].append(value_519)
                value_520 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_512, value_514, value_515, value_516, value_519)
            except (_Return, _Thrown) as _stmt_error:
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
                value_521 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_521)
                value_522 = _Cell(value_521)
                _stmt_stack[-1].append(value_522)
                value_523 = local_t2p_l126_a538c967b7_8.get()
                _stmt_stack[-1].append(value_523)
                value_524 = _Cell(value_523)
                _stmt_stack[-1].append(value_524)
                value_525 = _Cell("_menuWillShow")
                _stmt_stack[-1].append(value_525)
                value_526 = _Cell("Menu.prototype._menuWillShow")
                _stmt_stack[-1].append(value_526)
                value_527 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_527)
                value_528 = _Cell(value_527)
                _stmt_stack[-1].append(value_528)
                def value_529(capture0):
                    def invoke(argument1, argument2):
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_530 = capture0.get()
                        value_531 = _Cell(value_530)
                        return value_529(value_531)
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc), (state, capture0,))
                value_532 = _roots.keep(value_529(value_528))
                value_533 = _Cell(value_532)
                _stmt_stack[-1].append(value_533)
                value_534 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_522, value_524, value_525, value_526, value_533)
            except (_Return, _Thrown) as _stmt_error:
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
                value_535 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_535)
                value_536 = _Cell(value_535)
                _stmt_stack[-1].append(value_536)
                value_537 = local_t2p_l126_a538c967b7_8.get()
                _stmt_stack[-1].append(value_537)
                value_538 = _Cell(value_537)
                _stmt_stack[-1].append(value_538)
                value_539 = _Cell("_callMenuWillShow")
                _stmt_stack[-1].append(value_539)
                value_540 = _Cell("Menu.prototype._callMenuWillShow")
                _stmt_stack[-1].append(value_540)
                def value_541():
                    def invoke(argument0, argument1):
                        return unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_541()
                    return _Function(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6, invoke, clone, state._function_code(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6), (state, ))
                value_542 = _roots.keep(value_541())
                value_543 = _Cell(value_542)
                _stmt_stack[-1].append(value_543)
                value_544 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_536, value_538, value_539, value_540, value_543)
            except (_Return, _Thrown) as _stmt_error:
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
                value_545 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_545)
                value_546 = _Cell(value_545)
                _stmt_stack[-1].append(value_546)
                value_547 = local_t2p_l126_a538c967b7_8.get()
                _stmt_stack[-1].append(value_547)
                value_548 = _Cell(value_547)
                _stmt_stack[-1].append(value_548)
                value_549 = _Cell("popup")
                _stmt_stack[-1].append(value_549)
                value_550 = _Cell("Menu.prototype.popup")
                _stmt_stack[-1].append(value_550)
                value_551 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_551)
                value_552 = _Cell(value_551)
                _stmt_stack[-1].append(value_552)
                def value_553(capture0):
                    def invoke(argument1, argument2):
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_554 = capture0.get()
                        value_555 = _Cell(value_554)
                        return value_553(value_555)
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27), (state, capture0,))
                value_556 = _roots.keep(value_553(value_552))
                value_557 = _Cell(value_556)
                _stmt_stack[-1].append(value_557)
                value_558 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_546, value_548, value_549, value_550, value_557)
            except (_Return, _Thrown) as _stmt_error:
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
                value_559 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_559)
                value_560 = _Cell(value_559)
                _stmt_stack[-1].append(value_560)
                value_561 = local_t2p_l126_a538c967b7_8.get()
                _stmt_stack[-1].append(value_561)
                value_562 = _Cell(value_561)
                _stmt_stack[-1].append(value_562)
                value_563 = _Cell("closePopup")
                _stmt_stack[-1].append(value_563)
                value_564 = _Cell("Menu.prototype.closePopup")
                _stmt_stack[-1].append(value_564)
                value_565 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_565)
                value_566 = _Cell(value_565)
                _stmt_stack[-1].append(value_566)
                def value_567(capture0):
                    def invoke(argument1, argument2):
                        return unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_568 = capture0.get()
                        value_569 = _Cell(value_568)
                        return value_567(value_569)
                    return _Function(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2, invoke, clone, state._function_code(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2), (state, capture0,))
                value_570 = _roots.keep(value_567(value_566))
                value_571 = _Cell(value_570)
                _stmt_stack[-1].append(value_571)
                value_572 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_560, value_562, value_563, value_564, value_571)
            except (_Return, _Thrown) as _stmt_error:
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
                value_573 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_573)
                value_574 = _Cell(value_573)
                _stmt_stack[-1].append(value_574)
                value_575 = local_t2p_l126_a538c967b7_8.get()
                _stmt_stack[-1].append(value_575)
                value_576 = _Cell(value_575)
                _stmt_stack[-1].append(value_576)
                value_577 = _Cell("_executeCommand")
                _stmt_stack[-1].append(value_577)
                value_578 = _Cell("Menu.prototype._executeCommand")
                _stmt_stack[-1].append(value_578)
                value_579 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_579)
                value_580 = _Cell(value_579)
                _stmt_stack[-1].append(value_580)
                def value_581(capture0):
                    def invoke(argument1, argument2):
                        return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_582 = capture0.get()
                        value_583 = _Cell(value_582)
                        return value_581(value_583)
                    return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f), (state, capture0,))
                value_584 = _roots.keep(value_581(value_580))
                value_585 = _Cell(value_584)
                _stmt_stack[-1].append(value_585)
                value_586 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_574, value_576, value_577, value_578, value_585)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_587 = [_Cell(item) for item in ("_isCommandIdChecked", "_isCommandIdEnabled", "_shouldCommandIdWorkWhenHidden", "_isCommandIdVisible", "_getLabelForCommandId", "_getAccessibilityLabelForCommandId", "_getSecondaryLabelForCommandId", "_getIconForCommandId", "_getAcceleratorForCommandId", "_shouldRegisterAcceleratorForCommandId", "_getSharingItemForCommandId",)]
                        value_588 = _Vector(value_587, 11)
                        local_t2p_l151_9fc4f6207a_588 = _roots.bind(_Cell(value_588))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_590 = _roots.keep(local_t2p_l151_9fc4f6207a_588)
                    value_591 = value_590
                local_t2p_l152_3241db987f_591 = value_591
                _roots.scopes[-1].append(local_t2p_l152_3241db987f_591)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l153_32630c5be0_592 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_594 = local_t2p_l153_32630c5be0_592
                            value_595 = local_t2p_l152_3241db987f_591
                            if value_595 is None:
                                raise PortableFault(1, None)
                            value_596 = value_595.get()
                            value_597 = len(value_596.cells)
                            value_598 = int(value_597) & ((1 << 64) - 1)
                            value_599 = float(value_598)
                            value_600 = value_594 < value_599
                            value_601 = value_600
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_601:
                            break
                        try:
                            try:
                                value_602 = local_t2p_l152_3241db987f_591
                                if value_602 is None:
                                    raise PortableFault(1, None)
                                value_603 = value_602.get()
                                value_604 = local_t2p_l153_32630c5be0_592
                                value_605 = value_604
                                if math.isnan(value_605):
                                    value_605 = 0
                                elif math.isinf(value_605):
                                    value_605 = ((1 << 64) - 1) if value_605 > 0 else 0
                                else:
                                    value_605 = int(value_605)
                                value_606 = int(value_605) & ((1 << 64) - 1)
                                if value_606 < 0 or value_606 >= len(value_603.cells):
                                    raise PortableFault(1, None)
                                value_607 = value_603.cells[value_606].get()
                                local_t2p_l154_d6377fcd0c_607 = value_607
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_609 = local_t2p_l130_57da4bd172_33.get()
                                _stmt_stack[-1].append(value_609)
                                value_610 = _Cell(value_609)
                                _stmt_stack[-1].append(value_610)
                                value_611 = local_t2p_l126_a538c967b7_8.get()
                                _stmt_stack[-1].append(value_611)
                                value_612 = _Cell(value_611)
                                _stmt_stack[-1].append(value_612)
                                value_613 = local_t2p_l154_d6377fcd0c_607
                                value_614 = _Cell(value_613)
                                _stmt_stack[-1].append(value_614)
                                value_615 = local_t2p_l154_d6377fcd0c_607
                                value_616 = "Menu.prototype." + value_615
                                value_617 = _Cell(value_616)
                                _stmt_stack[-1].append(value_617)
                                value_618 = local_t2p_l130_57da4bd172_33.get()
                                _stmt_stack[-1].append(value_618)
                                value_619 = _Cell(value_618)
                                _stmt_stack[-1].append(value_619)
                                value_620 = local_t2p_l154_d6377fcd0c_607
                                value_621 = _Cell(value_620)
                                _stmt_stack[-1].append(value_621)
                                def value_622(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_623 = capture0.get()
                                        value_624 = _Cell(value_623)
                                        value_625 = capture1.get()
                                        value_626 = _Cell(value_625)
                                        return value_622(value_624, value_626)
                                    return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94), (state, capture0, capture1,))
                                value_627 = _roots.keep(value_622(value_619, value_621))
                                value_628 = _Cell(value_627)
                                _stmt_stack[-1].append(value_628)
                                value_629 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_610, value_612, value_614, value_617, value_628)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_630 = local_t2p_l153_32630c5be0_592
                                value_631 = value_630 + 1.0
                                local_t2p_l153_32630c5be0_592 = value_631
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
                value_632 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_632)
                value_633 = _Cell(value_632)
                _stmt_stack[-1].append(value_633)
                value_634 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_634)
                if value_634 is None:
                    raise PortableFault(1, None)
                value_635 = value_634.get()
                _stmt_stack[-1].append(value_635)
                value_636 = (value_635._fields[1].get() if value_635._addressed & (1 << 1) else value_635._fields[1])
                _stmt_stack[-1].append(value_636)
                value_637 = _Cell(value_636)
                _stmt_stack[-1].append(value_637)
                value_638 = _Cell("getApplicationMenu")
                _stmt_stack[-1].append(value_638)
                value_639 = _Cell("Menu.getApplicationMenu")
                _stmt_stack[-1].append(value_639)
                value_640 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_640)
                value_641 = _Cell(value_640)
                _stmt_stack[-1].append(value_641)
                def value_642(capture0):
                    def invoke(argument1, argument2):
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_643 = capture0.get()
                        value_644 = _Cell(value_643)
                        return value_642(value_644)
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35), (state, capture0,))
                value_645 = _roots.keep(value_642(value_641))
                value_646 = _Cell(value_645)
                _stmt_stack[-1].append(value_646)
                value_647 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_633, value_637, value_638, value_639, value_646)
            except (_Return, _Thrown) as _stmt_error:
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
                value_648 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_648)
                value_649 = _Cell(value_648)
                _stmt_stack[-1].append(value_649)
                value_650 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_650)
                if value_650 is None:
                    raise PortableFault(1, None)
                value_651 = value_650.get()
                _stmt_stack[-1].append(value_651)
                value_652 = (value_651._fields[1].get() if value_651._addressed & (1 << 1) else value_651._fields[1])
                _stmt_stack[-1].append(value_652)
                value_653 = _Cell(value_652)
                _stmt_stack[-1].append(value_653)
                value_654 = _Cell("setApplicationMenu")
                _stmt_stack[-1].append(value_654)
                value_655 = _Cell("Menu.setApplicationMenu")
                _stmt_stack[-1].append(value_655)
                value_656 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_656)
                value_657 = _Cell(value_656)
                _stmt_stack[-1].append(value_657)
                def value_658(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_659 = capture0.get()
                        value_660 = _Cell(value_659)
                        return value_658(value_660)
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1), (state, capture0,))
                value_661 = _roots.keep(value_658(value_657))
                value_662 = _Cell(value_661)
                _stmt_stack[-1].append(value_662)
                value_663 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_649, value_653, value_654, value_655, value_662)
            except (_Return, _Thrown) as _stmt_error:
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
                value_664 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_664)
                value_665 = _Cell(value_664)
                _stmt_stack[-1].append(value_665)
                value_666 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_666)
                if value_666 is None:
                    raise PortableFault(1, None)
                value_667 = value_666.get()
                _stmt_stack[-1].append(value_667)
                value_668 = (value_667._fields[1].get() if value_667._addressed & (1 << 1) else value_667._fields[1])
                _stmt_stack[-1].append(value_668)
                value_669 = _Cell(value_668)
                _stmt_stack[-1].append(value_669)
                value_670 = _Cell("buildFromTemplate")
                _stmt_stack[-1].append(value_670)
                value_671 = _Cell("Menu.buildFromTemplate")
                _stmt_stack[-1].append(value_671)
                value_672 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_672)
                value_673 = _Cell(value_672)
                _stmt_stack[-1].append(value_673)
                def value_674(capture0):
                    def invoke(argument1, argument2):
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_675 = capture0.get()
                        value_676 = _Cell(value_675)
                        return value_674(value_676)
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a), (state, capture0,))
                value_677 = _roots.keep(value_674(value_673))
                value_678 = _Cell(value_677)
                _stmt_stack[-1].append(value_678)
                value_679 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_665, value_669, value_670, value_671, value_678)
            except (_Return, _Thrown) as _stmt_error:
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
                value_680 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_680)
                value_681 = _Cell(value_680)
                _stmt_stack[-1].append(value_681)
                value_682 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_682)
                if value_682 is None:
                    raise PortableFault(1, None)
                value_683 = value_682.get()
                _stmt_stack[-1].append(value_683)
                value_684 = (value_683._fields[1].get() if value_683._addressed & (1 << 1) else value_683._fields[1])
                _stmt_stack[-1].append(value_684)
                value_685 = _Cell(value_684)
                _stmt_stack[-1].append(value_685)
                value_686 = _Cell("sendActionToFirstResponder")
                _stmt_stack[-1].append(value_686)
                value_687 = _Cell("Menu.sendActionToFirstResponder")
                _stmt_stack[-1].append(value_687)
                value_688 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_688)
                value_689 = _Cell(value_688)
                _stmt_stack[-1].append(value_689)
                def value_690(capture0):
                    def invoke(argument1, argument2):
                        return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_691 = capture0.get()
                        value_692 = _Cell(value_691)
                        return value_690(value_692)
                    return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4), (state, capture0,))
                value_693 = _roots.keep(value_690(value_689))
                value_694 = _Cell(value_693)
                _stmt_stack[-1].append(value_694)
                value_695 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_681, value_685, value_686, value_687, value_694)
            except (_Return, _Thrown) as _stmt_error:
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
                value_696 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_696)
                if value_696 is None:
                    raise PortableFault(1, None)
                value_697 = value_696.get()
                _stmt_stack[-1].append(value_697)
                value_698 = (value_697._fields[1].get() if value_697._addressed & (1 << 1) else value_697._fields[1])
                _stmt_stack[-1].append(value_698)
                value_699 = _Cell(value_698)
                _stmt_stack[-1].append(value_699)
                value_700 = _Cell("Menu")
                _stmt_stack[-1].append(value_700)
                value_701 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, value_700)
                _stmt_stack[-1].append(value_701)
                value_702 = _Cell(value_701)
                _stmt_stack[-1].append(value_702)
                value_703 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, value_699, value_702)
            except (_Return, _Thrown) as _stmt_error:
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
                value_704 = local_t2p_l126_a538c967b7_8.get()
                _stmt_stack[-1].append(value_704)
                value_705 = _Cell(value_704)
                _stmt_stack[-1].append(value_705)
                value_706 = _Cell("Menu.prototype")
                _stmt_stack[-1].append(value_706)
                value_707 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, value_706)
                _stmt_stack[-1].append(value_707)
                value_708 = _Cell(value_707)
                _stmt_stack[-1].append(value_708)
                value_709 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, value_705, value_708)
            except (_Return, _Thrown) as _stmt_error:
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
                value_710 = local_t2p_l130_57da4bd172_33.get()
                _stmt_stack[-1].append(value_710)
                if value_710 is None:
                    raise PortableFault(1, None)
                value_711 = value_710.get()
                _stmt_stack[-1].append(value_711)
                value_712 = (value_711._fields[2].get() if value_711._addressed & (1 << 2) else value_711._fields[2])
                _stmt_stack[-1].append(value_712)
                value_713 = _Cell(value_712)
                _stmt_stack[-1].append(value_713)
                value_714 = _Cell("MenuItem")
                _stmt_stack[-1].append(value_714)
                value_715 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, value_714)
                _stmt_stack[-1].append(value_715)
                value_716 = _Cell(value_715)
                _stmt_stack[-1].append(value_716)
                value_717 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, value_713, value_716)
            except (_Return, _Thrown) as _stmt_error:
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
                value_718 = local_t2p_l142_7614050236_327
                value_719 = _Cell(value_718)
                _stmt_stack[-1].append(value_719)
                value_720 = _Cell("MenuItem.prototype")
                _stmt_stack[-1].append(value_720)
                value_721 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, value_720)
                _stmt_stack[-1].append(value_721)
                value_722 = _Cell(value_721)
                _stmt_stack[-1].append(value_722)
                value_723 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, value_719, value_722)
            except (_Return, _Thrown) as _stmt_error:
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
                value_724 = local_t2p_l130_57da4bd172_33.get()
                _roots.operands[0].append(value_724)
                return value_724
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3 = True
    with state._heap.frame(state, (local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l208_22c452a454_0.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l209_724b6680cc_1.get()
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l210_0f00f135c2_2.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_9, value_11], 3))
                        local_t2p_l211_804722c2e7_12 = _roots.bind(_Cell(value_12))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l211_804722c2e7_12)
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11(state, local_t2p_l281_864fd093f5_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11"
    with state._heap.frame(state, (local_t2p_l281_864fd093f5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l281_864fd093f5_0.get()
                        value_3 = _Cell(value_2)
                        value_4 = _Vector([value_3], 1)
                        local_t2p_l282_eccd916f33_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l282_eccd916f33_4)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705(state, local_t2p_l302_10e8864d93_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705 = True
    with state._heap.frame(state, (local_t2p_l302_10e8864d93_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l302_10e8864d93_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(True)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _roots.keep(_Vector([value_3, value_6], 2))
                        local_t2p_l303_3e82642130_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l303_3e82642130_7)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5(state, local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5 = True
    with state._heap.frame(state, (local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l323_ed570822ba_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(0.0)
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l324_b4cf9a5979_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_4, value_7, value_9], 3))
                        local_t2p_l325_70cef00322_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l325_70cef00322_10)
                    value_13 = value_12
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd(state, local_t2p_l341_e05c5baa67_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd = True
    with state._heap.frame(state, (local_t2p_l341_e05c5baa67_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l341_e05c5baa67_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell("label")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _roots.keep(_Vector([value_3, value_6], 2))
                        local_t2p_l342_b343c6b969_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l342_b343c6b969_7)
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe(state, local_t2p_l354_3cc7795cc5_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe"
    with state._heap.frame(state, (local_t2p_l354_3cc7795cc5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l354_3cc7795cc5_0.get()
                        if value_2 is None:
                            raise PortableFault(1, None)
                        value_3 = value_2.get()
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l355_f589554cb5_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l355_f589554cb5_5)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f(state, local_t2p_l387_4172b1a838_0, local_t2p_l388_6f31287587_1, local_t2p_l389_3da7494dc8_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f, unit_42844f8c6129, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f = True
    with state._heap.frame(state, (local_t2p_l387_4172b1a838_0, local_t2p_l388_6f31287587_1, local_t2p_l389_3da7494dc8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l387_4172b1a838_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l388_6f31287587_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("role")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5(state, value_5, value_10)
                _stmt_stack[-1].append(value_11)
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
                        local_t2p_l427_7597dba74e_9 = _roots.bind(_Cell(value_9))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l427_7597dba74e_9)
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1(state, local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1, unit_232313f05355, unit_628c875e6a60, unit_7d7329cf44ae, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1 = True
    with state._heap.frame(state, (local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l472_0e053d156a_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l473_c953517ffb_7 = value_7
                _roots.scopes[-1].append(local_t2p_l473_c953517ffb_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l473_c953517ffb_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_10)
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l473_c953517ffb_7
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell("constructor")
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l470_0dc2b312c2_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_17, value_21)
                    value_23 = not (value_22)
                    value_12 = value_23
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_24 = _Cell("Invalid menu")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_24)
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
            try:
                value_26 = None
                try:
                    value_28 = local_t2p_l470_0dc2b312c2_0.get()
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                value_31 = local_t2p_l473_c953517ffb_7
                if value_26 is not None:
                    raise value_26
                value_27._cell(5).value = value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l470_0dc2b312c2_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_37)
                with _roots.heap.scope_context:
                    try:
                        value_38 = _Vector([], 0)
                        local_t2p_l474_1c07885d0b_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l474_1c07885d0b_38)
                    value_41 = value_40
                if value_36 is None:
                    raise PortableFault(1, None)
                value_42 = value_36.invoke("applicationMenuWasSet", value_37, value_41)
                _stmt_stack[-1].append(value_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l473_c953517ffb_7
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l473_c953517ffb_7
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("_callMenuWillShow")
                        _stmt_stack[-1].append(value_48)
                        def value_49():
                            def invoke():
                                return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae(state)
                            def clone():
                                return value_49()
                            return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae), (state, ))
                        value_50 = _roots.keep(value_49())
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_47, value_48, value_51)
                        _stmt_stack[-1].append(value_52)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_53 = local_t2p_l470_0dc2b312c2_0.get()
                        _stmt_stack[-1].append(value_53)
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[4].get() if value_54._addressed & (1 << 4) else value_54._fields[4])
                        _stmt_stack[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l473_c953517ffb_7
                        with _roots.heap.scope_context:
                            try:
                                value_59 = _Vector([], 0)
                                local_t2p_l475_7e914a0058_59 = _roots.bind(_Cell(value_59))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_61 = _roots.keep(local_t2p_l475_7e914a0058_59)
                            value_62 = value_61
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_63 = value_57.invoke("setApplicationMenu", value_58, value_62)
                        _stmt_stack[-1].append(value_63)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_64)
                _roots.operands[0].append(value_64)
                return value_64
            except (_Return, _Thrown) as _stmt_error:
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
