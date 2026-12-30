# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6 = False
def fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6(state, local_t2p_l29680_1ac6c68a4d_0):
    "Generated function: fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6"
    global _linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6, unit_3f8271ac03cf, unit_978244ecfe9e, unit_ac2a4879f67a, unit_afafec92a2a5, unit_c5fed1039dd5, unit_f352d4d30781
    if not _linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6:
        from pcc_electron.runtime.units.runtime_source import electron_path_metadata_51428a3807 as unit_3f8271ac03cf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source import electron_main_metadata_5cbf3b28a1 as unit_f352d4d30781
        _linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6 = True
    with state._heap.frame(state, (local_t2p_l29680_1ac6c68a4d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l29680_1ac6c68a4d_0.get()
                value_3 = value_2 == "delimiter"
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84(state)
                        value_5 = value_4 != "macos"
                        if value_5:
                            _stmt_stack.append([])
                            try:
                                value_6 = _Cell("t2p: Electron path.delimiter requires its qualified executing platform")
                                _stmt_stack[-1].append(value_6)
                                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_6)
                                _stmt_stack[-1].append(value_7)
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
                        value_8 = _Cell(":")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_8)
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
            with _roots.heap.statement_context:
                value_10 = local_t2p_l29680_1ac6c68a4d_0.get()
                value_11 = value_10 == "join"
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84(state)
                        value_13 = value_12 != "macos"
                        if value_13:
                            _stmt_stack.append([])
                            try:
                                value_14 = _Cell("t2p: Electron path.join requires its qualified executing platform")
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_14)
                                _stmt_stack[-1].append(value_15)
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
                        value_16 = state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                        value_18 = value_17 == 0
                        if value_18:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_19 = _Cell("join")
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, value_19)
                                    _stmt_stack[-1].append(value_20)
                                    local_t2p_l29681_c344937441_20 = value_20
                                    _roots.scopes[-1].append(local_t2p_l29681_c344937441_20)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_22 = local_t2p_l29681_c344937441_20
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l29681_c344937441_20
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = local_t2p_l29681_c344937441_20
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(False)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(True)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l29680_1ac6c68a4d_0.get()
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    def value_38(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_39 = capture0.get()
                                            value_40 = _Cell(value_39)
                                            return value_38(value_40)
                                        return _Function(fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5, invoke, clone, state._function_code(fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5), (state, capture0,))
                                    value_41 = _roots.keep(value_38(value_37))
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_25, value_29, value_33, value_34, value_35, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a.value = _storage._store_722c8d56560652(state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a.value, value_43)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_44 = state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _storage._read_tag_722c8d56560652(value_44, _roots.operands[-1])
                                    value_46 = value_45 == 7
                                    if value_46:
                                        def value_47():
                                            try:
                                                value_48 = None
                                                try:
                                                    value_50 = state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a.get()
                                                    if value_50.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_51 = value_50._read(0)
                                                    if value_51 is None:
                                                        raise PortableFault(1, None)
                                                    value_52 = value_51.get()
                                                    value_49 = value_52
                                                except PortableFault as value_53:
                                                    value_48 = value_53
                                                    value_49 = None
                                                if value_48 is not None:
                                                    raise value_48
                                                value_49._cell(2).value = "node:path.join requires its original nonconstructor diagnostic"
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_47()
                                    else:
                                        pass
                        else:
                            pass
                    try:
                        value_54 = state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a.get()
                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                        _roots.operands[0].append(value_55)
                        return value_55
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l29680_1ac6c68a4d_0.get()
                value_57 = value_56 != "dirname"
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l29680_1ac6c68a4d_0.get()
                        value_59 = "t2p: Electron path export needs its source runtime: " + value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_60)
                        _stmt_stack[-1].append(value_61)
                        _roots.operands[0].append(value_61)
                        return value_61
                    except (_Return, _Thrown) as _stmt_error:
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
                value_62 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84(state)
                value_63 = value_62 != "macos"
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = _Cell("t2p: Electron dirname requires its qualified executing platform")
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_64)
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
                value_66 = state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _storage._read_tag_722c8d56560652(value_66, _roots.operands[-1])
                value_68 = value_67 == 0
                if value_68:
                    with _roots.heap.scope_context:
                        try:
                            value_69 = state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989.get()
                            local_t2p_l29682_ea4c0b22db_69 = value_69
                            _roots.scopes[-1].append(local_t2p_l29682_ea4c0b22db_69)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l29682_ea4c0b22db_69
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l29682_ea4c0b22db_69
                            if value_75 is None:
                                raise PortableFault(1, None)
                            value_76 = value_75.get()
                            _stmt_stack[-1].append(value_76)
                            value_77 = (value_76._fields[2].get() if value_76._addressed & (1 << 2) else value_76._fields[2])
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l29682_ea4c0b22db_69
                            if value_79 is None:
                                raise PortableFault(1, None)
                            value_80 = value_79.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = (value_80._fields[3].get() if value_80._addressed & (1 << 3) else value_80._fields[3])
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l29682_ea4c0b22db_69
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83.get()
                            _stmt_stack[-1].append(value_84)
                            value_85 = (value_84._fields[4].get() if value_84._addressed & (1 << 4) else value_84._fields[4])
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(True)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l29680_1ac6c68a4d_0.get()
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            def value_90(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_91 = capture0.get()
                                    value_92 = _Cell(value_91)
                                    return value_90(value_92)
                                return _Function(fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821, invoke, clone, state._function_code(fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821), (state, capture0,))
                            value_93 = _roots.keep(value_90(value_89))
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_74, value_78, value_82, value_86, value_87, value_94)
                            _stmt_stack[-1].append(value_95)
                            state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.value = _storage._store_722c8d56560652(state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.value, value_95)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_96 = state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.get()
                            _stmt_stack[-1].append(value_96)
                            value_97 = _storage._read_tag_722c8d56560652(value_96, _roots.operands[-1])
                            value_98 = value_97 == 7
                            if value_98:
                                try:
                                    value_99 = None
                                    try:
                                        value_101 = state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.get()
                                        if value_101.tag != 7:
                                            raise PortableFault(1, None)
                                        value_102 = value_101._read(0)
                                        if value_102 is None:
                                            raise PortableFault(1, None)
                                        value_103 = value_102.get()
                                        value_100 = value_103
                                    except PortableFault as value_104:
                                        value_99 = value_104
                                        value_100 = None
                                    if value_99 is not None:
                                        raise value_99
                                    value_100._cell(2).value = "node:path.dirname requires its original nonconstructor diagnostic"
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
                value_105 = state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.get()
                value_106 = _storage._copy_722c8d56560652(value_105, False)
                _roots.operands[0].append(value_106)
                return value_106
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

_linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5 = False
def fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5(state, local_t2p_l29683_ab46a755cc_0, local_t2p_l29684_d74f35e5f2_1, local_t2p_l29685_6a5d493af0_2, local_t2p_l29686_15d865989a_3, local_t2p_l29687_4c48856108_4):
    "Generated function: fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5"
    global _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5, unit_c1eb4adb27b5
    if not _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5:
        from pcc_node_runtime.runtime.units.runtime_source import node_path_b18b561cee as unit_c1eb4adb27b5
        _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5 = True
    with state._heap.frame(state, (local_t2p_l29683_ab46a755cc_0, local_t2p_l29684_d74f35e5f2_1, local_t2p_l29685_6a5d493af0_2, local_t2p_l29686_15d865989a_3, local_t2p_l29687_4c48856108_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l29683_ab46a755cc_0.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l29687_4c48856108_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c1eb4adb27b5.fn_t2p_rt_node_path_ts_jsNodePathCall_4537__12f335e65a(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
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

_linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821 = False
def fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821(state, local_t2p_l29688_607f6c465f_0, local_t2p_l29689_9e04111768_1, local_t2p_l29690_64d411efc4_2, local_t2p_l29691_ac58e9b5d2_3, local_t2p_l29692_62130584a2_4):
    "Generated function: fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821"
    global _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821, unit_c1eb4adb27b5
    if not _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821:
        from pcc_node_runtime.runtime.units.runtime_source import node_path_b18b561cee as unit_c1eb4adb27b5
        _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821 = True
    with state._heap.frame(state, (local_t2p_l29688_607f6c465f_0, local_t2p_l29689_9e04111768_1, local_t2p_l29690_64d411efc4_2, local_t2p_l29691_ac58e9b5d2_3, local_t2p_l29692_62130584a2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l29688_607f6c465f_0.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l29692_62130584a2_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c1eb4adb27b5.fn_t2p_rt_node_path_ts_jsNodePathCall_4537__12f335e65a(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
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

_linked_fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c = False
def fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c(state):
    "Generated function: fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c"
    global _linked_fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c = True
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

_linked_fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c = False
def fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c(state):
    "Generated function: fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c"
    global _linked_fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c = True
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

def fn_t2p_rt_electron_path_ts_t2p_u7432705f727_227bff77b5(state):
    "Generated function: fn_t2p_rt_electron_path_ts_t2p_u7432705f727_227bff77b5"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c(state)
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

def fn_t2p_rt_electron_path_ts_t2p_u7432705f727_6544b336fc(state):
    "Generated function: fn_t2p_rt_electron_path_ts_t2p_u7432705f727_6544b336fc"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c(state)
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
