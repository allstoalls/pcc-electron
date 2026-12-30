# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a = False
def fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a(state) -> bool:
    "Generated function: fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a"
    global _linked_fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84(state)
                value_2 = value_1 == "macos"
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

_linked_fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90 = False
def fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90(state):
    "Generated function: fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90"
    global _linked_fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90, unit_232313f05355, unit_35b2b64fa375, unit_754d3101d69a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_afafec92a2a5, unit_b2847abc238c, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import node_environment_6e3c00263a as unit_35b2b64fa375
        from pcc_node_runtime.runtime.units.runtime_source import node_child_process_metadata_009583a66b as unit_754d3101d69a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_node_runtime.runtime.units.runtime_source import node_process_versions_7350766dba as unit_b2847abc238c
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95.get()
                        value_5 = _storage._copy_722c8d56560652(value_4, False)
                        _roots.operands[0].append(value_5)
                        return value_5
                    finally:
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
                value_6 = fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a(state)
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: Electron main process requires its qualified executing platform")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_8)
                        _stmt_stack[-1].append(value_9)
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
                with _roots.heap.scope_context:
                    try:
                        value_10 = [_Cell(item) for item in ("versions", "platform", "stdout", "env", "type", "pid",)]
                        value_11 = _Vector(value_10, 6)
                        local_t2p_l24745_b41f683cce_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l24745_b41f683cce_11)
                    value_14 = value_13
                local_t2p_l24746_bd380023a0_14 = value_14
                _roots.scopes[-1].append(local_t2p_l24746_bd380023a0_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_16)
                value_17 = value_16
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("Node EventEmitter.prototype")
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l24747_519ef1e641_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l24747_519ef1e641_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_19, value_20, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l24748_748025a705_27 = value_27
                _roots.scopes[-1].append(local_t2p_l24748_748025a705_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l24748_748025a705_27
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("Node process.prototype")
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    try:
                        value_33 = _Vector([], 0)
                        local_t2p_l24749_be3b9a0056_33 = _roots.bind(_Cell(value_33))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l24749_be3b9a0056_33)
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(False)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_31, value_32, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l24750_f184253d74_39 = value_39
                _roots.scopes[-1].append(local_t2p_l24750_f184253d74_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l24750_f184253d74_39
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("Electron main process")
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l24746_bd380023a0_14
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_43, value_44, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l24751_1fbdbbbf99_48 = value_48
                _roots.scopes[-1].append(local_t2p_l24751_1fbdbbbf99_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_50)
                local_t2p_l24752_4825632c50_50 = value_50
                _roots.scopes[-1].append(local_t2p_l24752_4825632c50_50)
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l24751_1fbdbbbf99_48
                value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                value_54 = value_53 != 7
                value_55 = value_54
                if not value_54:
                    value_56 = local_t2p_l24752_4825632c50_50
                    value_57 = _storage._read_tag_722c8d56560652(value_56, _roots.operands[-1])
                    value_58 = value_57 != 7
                    value_55 = value_58
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_59 = _Cell("t2p: missing Electron main process object")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        _roots.operands[0].append(value_60)
                        return value_60
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l24751_1fbdbbbf99_48
                value_62 = _storage._copy_722c8d56560652(value_61, False)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_64 = _Cell("toStringTag")
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _roots.keep(_Vector([value_66], 1))
                        local_t2p_l24753_46d2252854_67 = _roots.bind(_Cell(value_67))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = _roots.keep(local_t2p_l24753_46d2252854_67)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_63, value_71)
                _stmt_stack[-1].append(value_72)
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = local_t2p_l24751_1fbdbbbf99_48
                value_74 = _storage._copy_722c8d56560652(value_73, False)
                state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95.value = _storage._store_722c8d56560652(state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95.value, value_74)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l24754_67bc56dc30_74 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_76 = local_t2p_l24754_67bc56dc30_74
                            value_77 = state.global_t2p_rt_node_process_versions_ts_processV_6ae26e38af.get()
                            if value_77 is None:
                                raise PortableFault(1, None)
                            value_78 = value_77.get()
                            value_79 = len(value_78.cells)
                            value_80 = int(value_79) & ((1 << 64) - 1)
                            value_81 = float(value_80)
                            value_82 = value_76 < value_81
                            value_83 = value_82
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_83:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_84 = state.global_t2p_rt_node_process_versions_ts_processV_6ae26e38af.get()
                                    if value_84 is None:
                                        raise PortableFault(1, None)
                                    value_85 = value_84.get()
                                    value_86 = local_t2p_l24754_67bc56dc30_74
                                    value_87 = value_86
                                    if math.isnan(value_87):
                                        value_87 = 0
                                    elif math.isinf(value_87):
                                        value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                                    else:
                                        value_87 = int(value_87)
                                    value_88 = int(value_87) & ((1 << 64) - 1)
                                    if value_88 < 0 or value_88 >= len(value_85.cells):
                                        raise PortableFault(1, None)
                                    value_89 = value_85.cells[value_88].get()
                                    local_t2p_l24755_20c62ed692_89 = value_89
                                    _roots.scopes[-1].append(local_t2p_l24755_20c62ed692_89)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l24752_4825632c50_50
                                    if value_91.tag != 7:
                                        raise PortableFault(1, None)
                                    value_92 = value_91._read(0)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l24755_20c62ed692_89
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l24755_20c62ed692_89
                                    if value_98 is None:
                                        raise PortableFault(1, None)
                                    value_99 = value_98.get()
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = (value_99._fields[1].get() if value_99._addressed & (1 << 1) else value_99._fields[1])
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l24755_20c62ed692_89
                                    if value_104 is None:
                                        raise PortableFault(1, None)
                                    value_105 = value_104.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = (value_105._fields[2].get() if value_105._addressed & (1 << 2) else value_105._fields[2])
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l24755_20c62ed692_89
                                    if value_108 is None:
                                        raise PortableFault(1, None)
                                    value_109 = value_108.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = (value_109._fields[3].get() if value_109._addressed & (1 << 3) else value_109._fields[3])
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = local_t2p_l24755_20c62ed692_89
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = (value_113._fields[4].get() if value_113._addressed & (1 << 4) else value_113._fields[4])
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_93, value_97, value_103, value_107, value_111, value_115)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_117 = local_t2p_l24754_67bc56dc30_74
                                value_118 = value_117 + 1.0
                                local_t2p_l24754_67bc56dc30_74 = value_118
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
                value_119 = local_t2p_l24751_1fbdbbbf99_48
                if value_119.tag != 7:
                    raise PortableFault(1, None)
                value_120 = value_119._read(0)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("versions")
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l24752_4825632c50_50
                value_124 = _storage._copy_722c8d56560652(value_123, False)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(True)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(False)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(True)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_121, value_122, value_125, value_126, value_127, value_128)
            except (_Return, _Thrown) as _stmt_error:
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
                value_130 = local_t2p_l24751_1fbdbbbf99_48
                if value_130.tag != 7:
                    raise PortableFault(1, None)
                value_131 = value_130._read(0)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell("platform")
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("darwin")
                _stmt_stack[-1].append(value_134)
                value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(True)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(False)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(True)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_132, value_133, value_136, value_137, value_138, value_139)
            except (_Return, _Thrown) as _stmt_error:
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
                value_141 = state.global_t2p_rt_node_child_process_metadata_ts_no_12fd4cd73d.get()
                local_t2p_l24756_83d57c1649_141 = value_141
                _roots.scopes[-1].append(local_t2p_l24756_83d57c1649_141)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_143 = local_t2p_l24751_1fbdbbbf99_48
                if value_143.tag != 7:
                    raise PortableFault(1, None)
                value_144 = value_143._read(0)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("stdout")
                _stmt_stack[-1].append(value_146)
                value_147 = local_t2p_l24756_83d57c1649_141
                if value_147 is None:
                    raise PortableFault(1, None)
                value_148 = value_147.get()
                _stmt_stack[-1].append(value_148)
                value_149 = (value_148._fields[0].get() if value_148._addressed & (1 << 0) else value_148._fields[0])
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = local_t2p_l24756_83d57c1649_141
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151.get()
                _stmt_stack[-1].append(value_152)
                value_153 = (value_152._fields[1].get() if value_152._addressed & (1 << 1) else value_152._fields[1])
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = local_t2p_l24756_83d57c1649_141
                if value_155 is None:
                    raise PortableFault(1, None)
                value_156 = value_155.get()
                _stmt_stack[-1].append(value_156)
                value_157 = (value_156._fields[2].get() if value_156._addressed & (1 << 2) else value_156._fields[2])
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(False)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(True)
                _stmt_stack[-1].append(value_160)
                def value_161():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_161()
                    return _Function(fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677, invoke, clone, state._function_code(fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677), (state, ))
                value_162 = _roots.keep(value_161())
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_150, value_154, value_158, value_159, value_160, value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(True)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_145, value_146, value_165, value_167, value_168)
            except (_Return, _Thrown) as _stmt_error:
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
                value_170 = local_t2p_l24751_1fbdbbbf99_48
                if value_170.tag != 7:
                    raise PortableFault(1, None)
                value_171 = value_170._read(0)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("env")
                _stmt_stack[-1].append(value_173)
                value_174 = unit_35b2b64fa375.fn_t2p_rt_node_environment_ts_jsNodeEnviron_cd364bde36(state)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(True)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(True)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(True)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_172, value_173, value_175, value_176, value_177, value_178)
            except (_Return, _Thrown) as _stmt_error:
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
                value_180 = local_t2p_l24751_1fbdbbbf99_48
                if value_180.tag != 7:
                    raise PortableFault(1, None)
                value_181 = value_180._read(0)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell("type")
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell("browser")
                _stmt_stack[-1].append(value_184)
                value_185 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(True)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(False)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(True)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_182, value_183, value_186, value_187, value_188, value_189)
            except (_Return, _Thrown) as _stmt_error:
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
                value_191 = local_t2p_l24751_1fbdbbbf99_48
                if value_191.tag != 7:
                    raise PortableFault(1, None)
                value_192 = value_191._read(0)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell("pid")
                _stmt_stack[-1].append(value_194)
                value_195 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessId_553_8426ab8a8e(state)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(True)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(False)
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(True)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_193, value_194, value_198, value_199, value_200, value_201)
            except (_Return, _Thrown) as _stmt_error:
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
                value_203 = None
                try:
                    value_205 = local_t2p_l24751_1fbdbbbf99_48
                    if value_205.tag != 7:
                        raise PortableFault(1, None)
                    value_206 = value_205._read(0)
                    if value_206 is None:
                        raise PortableFault(1, None)
                    value_207 = value_206.get()
                    value_204 = value_207
                except PortableFault as value_208:
                    value_203 = value_208
                    value_204 = None
                if value_203 is not None:
                    raise value_203
                value_204._cell(8).value = "process"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_209 = local_t2p_l24751_1fbdbbbf99_48
                if value_209.tag != 7:
                    raise PortableFault(1, None)
                value_210 = value_209._read(0)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_212)
                value_213 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell("process")
                _stmt_stack[-1].append(value_215)
                value_216 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(False)
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(True)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell(False)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_211, value_214, value_217, value_218, value_219, value_220)
            except (_Return, _Thrown) as _stmt_error:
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
                value_222 = local_t2p_l24751_1fbdbbbf99_48
                value_223 = _storage._copy_722c8d56560652(value_222, False)
                _roots.operands[0].append(value_223)
                return value_223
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

_linked_fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677 = False
def fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677(state, local_t2p_l24757_123fdfc865_0, local_t2p_l24758_6a203ee150_1, local_t2p_l24759_539ee9c5f6_2, local_t2p_l24760_bc22e3ba10_3):
    "Generated function: fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677"
    global _linked_fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677, unit_dc669b8bd2cf
    if not _linked_fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677:
        from pcc_node_runtime.runtime.units.runtime_source.node_net_socket_46540c9c6b.functions import part_7 as unit_dc669b8bd2cf
        _linked_fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677 = True
    with state._heap.frame(state, (local_t2p_l24757_123fdfc865_0, local_t2p_l24758_6a203ee150_1, local_t2p_l24759_539ee9c5f6_2, local_t2p_l24760_bc22e3ba10_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = unit_dc669b8bd2cf.fn_t2p_rt_node_net_socket_ts_jsNodeProcessS_5af1ec7288(state)
                _stmt_stack[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad = False
def fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad(state):
    "Generated function: fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad"
    global _linked_fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_main_process_ts_t2p_u743_7a106f82bf(state):
    "Generated function: fn_t2p_rt_electron_main_process_ts_t2p_u743_7a106f82bf"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
