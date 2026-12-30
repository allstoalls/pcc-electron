# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6 = False
def fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6(state, local_t2p_l0_f2d30b3280_0):
    "Generated function: fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6"
    global _linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6, unit_3f8271ac03cf, unit_4d89f1d7a209, unit_51fda80c043a, unit_ac73ed8aef22, unit_afafec92a2a5, unit_f352d4d30781
    if not _linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6:
        from pcc_electron.runtime.units.runtime_source import electron_path_metadata_51428a3807 as unit_3f8271ac03cf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_electron.runtime.units.runtime_source import electron_main_metadata_5cbf3b28a1 as unit_f352d4d30781
        _linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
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
                                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_6)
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
                        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_8)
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
                value_10 = local_t2p_l0_f2d30b3280_0.get()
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
                                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_14)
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
                        value_17 = value_16.tag
                        value_18 = value_17 == 0
                        if value_18:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_19 = _Cell("join")
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, value_19)
                                    _stmt_stack[-1].append(value_20)
                                    local_t2p_l1_135d58562b_20 = value_20
                                    _roots.scopes[-1].append(local_t2p_l1_135d58562b_20)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_22 = local_t2p_l1_135d58562b_20
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l1_135d58562b_20
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = local_t2p_l1_135d58562b_20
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
                                    value_36 = local_t2p_l0_f2d30b3280_0.get()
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
                                    value_43 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_25, value_29, value_33, value_34, value_35, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a.value = value_43
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_45 = value_44.tag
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
                        _roots.operands[0].append(value_54)
                        return value_54
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l0_f2d30b3280_0.get()
                value_56 = value_55 != "dirname"
                if value_56:
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l0_f2d30b3280_0.get()
                        value_58 = "t2p: Electron path export needs its source runtime: " + value_57
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_59)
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
                value_61 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84(state)
                value_62 = value_61 != "macos"
                if value_62:
                    _stmt_stack.append([])
                    try:
                        value_63 = _Cell("t2p: Electron dirname requires its qualified executing platform")
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_63)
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
                value_65 = state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.get()
                _stmt_stack[-1].append(value_65)
                value_66 = value_65.tag
                value_67 = value_66 == 0
                if value_67:
                    with _roots.heap.scope_context:
                        try:
                            value_68 = state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989.get()
                            local_t2p_l2_2f5406a576_68 = value_68
                            _roots.scopes[-1].append(local_t2p_l2_2f5406a576_68)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_70 = local_t2p_l2_2f5406a576_68
                            if value_70 is None:
                                raise PortableFault(1, None)
                            value_71 = value_70.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = (value_71._fields[1].get() if value_71._addressed & (1 << 1) else value_71._fields[1])
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = local_t2p_l2_2f5406a576_68
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = (value_75._fields[2].get() if value_75._addressed & (1 << 2) else value_75._fields[2])
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l2_2f5406a576_68
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = (value_79._fields[3].get() if value_79._addressed & (1 << 3) else value_79._fields[3])
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l2_2f5406a576_68
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = (value_83._fields[4].get() if value_83._addressed & (1 << 4) else value_83._fields[4])
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(True)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l0_f2d30b3280_0.get()
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            def value_89(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_90 = capture0.get()
                                    value_91 = _Cell(value_90)
                                    return value_89(value_91)
                                return _Function(fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821, invoke, clone, state._function_code(fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821), (state, capture0,))
                            value_92 = _roots.keep(value_89(value_88))
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_73, value_77, value_81, value_85, value_86, value_93)
                            _stmt_stack[-1].append(value_94)
                            state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.value = value_94
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_95 = state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.get()
                            _stmt_stack[-1].append(value_95)
                            value_96 = value_95.tag
                            value_97 = value_96 == 7
                            if value_97:
                                try:
                                    value_98 = None
                                    try:
                                        value_100 = state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.get()
                                        if value_100.tag != 7:
                                            raise PortableFault(1, None)
                                        value_101 = value_100._read(0)
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        value_99 = value_102
                                    except PortableFault as value_103:
                                        value_98 = value_103
                                        value_99 = None
                                    if value_98 is not None:
                                        raise value_98
                                    value_99._cell(2).value = "node:path.dirname requires its original nonconstructor diagnostic"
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
                value_104 = state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.get()
                _roots.operands[0].append(value_104)
                return value_104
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
def fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, local_t2p_l5_b0cb50bf84_2, local_t2p_l6_67104717c4_3, local_t2p_l7_cf2c831fd4_4):
    "Generated function: fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5"
    global _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5, unit_c1eb4adb27b5
    if not _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5:
        from pcc_node_runtime.runtime.units.runtime_source import node_path_b18b561cee as unit_c1eb4adb27b5
        _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5 = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, local_t2p_l5_b0cb50bf84_2, local_t2p_l6_67104717c4_3, local_t2p_l7_cf2c831fd4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3_4724bf89c3_0.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7_cf2c831fd4_4.get()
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
def fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, local_t2p_l11_3de17e38ad_3, local_t2p_l12_ce5cecb714_4):
    "Generated function: fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821"
    global _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821, unit_c1eb4adb27b5
    if not _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821:
        from pcc_node_runtime.runtime.units.runtime_source import node_path_b18b561cee as unit_c1eb4adb27b5
        _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821 = True
    with state._heap.frame(state, (local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, local_t2p_l11_3de17e38ad_3, local_t2p_l12_ce5cecb714_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l8_73d7c64049_0.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l12_ce5cecb714_4.get()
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
    global _linked_fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
    global _linked_fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
