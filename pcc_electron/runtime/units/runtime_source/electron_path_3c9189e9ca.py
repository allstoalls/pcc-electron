# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_e30589ba55 = False
def fn_t2p_rt_electron_path_ts_jsElectronPathBi_e30589ba55(state, local_t2p_l14209_867a066faa_0):
    "Generated function: fn_t2p_rt_electron_path_ts_jsElectronPathBi_e30589ba55"
    global _linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_e30589ba55, unit_3f8271ac03cf, unit_73e301235121, unit_8bbb157562b1, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_e30589ba55:
        from pcc_electron.runtime.units.runtime_source import electron_path_metadata_51428a3807 as unit_3f8271ac03cf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_e30589ba55 = True
    with state._heap.frame(state, (local_t2p_l14209_867a066faa_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14209_867a066faa_0.get()
                value_3 = value_2 != "dirname"
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l14209_867a066faa_0.get()
                        value_5 = "t2p: Electron path export needs its source runtime: " + value_4
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_3318eb991c(state)
                value_9 = value_8 != "macos"
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = _Cell("t2p: Electron dirname requires its qualified executing platform")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_10)
                        _roots.operands[-1].append(value_11)
                        _roots.operands[0].append(value_11)
                        return value_11
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = state.global_t2p_rt_electron_path_ts_dirnameValue_419_2e1bd4044b.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                value_14 = value_13 == 0
                if value_14:
                    with _roots.heap.scope_context:
                        try:
                            value_15 = state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989.get()
                            local_t2p_l14210_456befd04a_15 = _roots.bind(_Cell(value_15))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_17 = local_t2p_l14210_456befd04a_15.get()
                            _roots.operands[-1].append(value_17)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            _roots.operands[-1].append(value_18)
                            value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = local_t2p_l14210_456befd04a_15.get()
                            _roots.operands[-1].append(value_21)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = local_t2p_l14210_456befd04a_15.get()
                            _roots.operands[-1].append(value_25)
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = local_t2p_l14210_456befd04a_15.get()
                            _roots.operands[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = (value_30._fields[4].get() if value_30._addressed & (1 << 4) else value_30._fields[4])
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(True)
                            _roots.operands[-1].append(value_33)
                            value_34 = local_t2p_l14209_867a066faa_0.get()
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            def value_36(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_t2p_rt_electron_path_ts_t2p_static_fn_88_4f105e69b3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_37 = capture0.get()
                                    value_38 = _Cell(value_37)
                                    return value_36(value_38)
                                return _Function(fn_t2p_rt_electron_path_ts_t2p_static_fn_88_4f105e69b3, invoke, clone, state._function_code(fn_t2p_rt_electron_path_ts_t2p_static_fn_88_4f105e69b3), (state, capture0,))
                            value_39 = _roots.keep(value_36(value_35))
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_20, value_24, value_28, value_32, value_33, value_40)
                            _roots.operands[-1].append(value_41)
                            state.global_t2p_rt_electron_path_ts_dirnameValue_419_2e1bd4044b.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_electron_path_ts_dirnameValue_419_2e1bd4044b.value, value_41)
                        with _roots.heap.statement_context:
                            value_42 = state.global_t2p_rt_electron_path_ts_dirnameValue_419_2e1bd4044b.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _storage._read_tag_37f69ecb266d05(value_42, _roots.operands[-1])
                            value_44 = value_43 == 6
                            if value_44:
                                try:
                                    value_45 = None
                                    try:
                                        value_47 = state.global_t2p_rt_electron_path_ts_dirnameValue_419_2e1bd4044b.get()
                                        if value_47.tag != 6:
                                            raise PortableFault(1, None)
                                        value_48 = value_47._read(0)
                                        if value_48 is None:
                                            raise PortableFault(1, None)
                                        value_49 = value_48.get()
                                        value_46 = value_49
                                    except PortableFault as value_50:
                                        value_45 = value_50
                                        value_46 = None
                                    if value_45 is not None:
                                        raise value_45
                                    value_46._cell(2).value = "node:path.dirname requires its original nonconstructor diagnostic"
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                else:
                    pass
            try:
                value_51 = state.global_t2p_rt_electron_path_ts_dirnameValue_419_2e1bd4044b.get()
                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                _roots.operands[0].append(value_52)
                return value_52
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_88_4f105e69b3 = False
def fn_t2p_rt_electron_path_ts_t2p_static_fn_88_4f105e69b3(state, local_t2p_l14211_2a4bb48970_0, local_t2p_l14212_2c3171230e_1, local_t2p_l14213_c6ac140cfd_2, local_t2p_l14214_389bb66a79_3, local_t2p_l14215_60aa0895ca_4):
    "Generated function: fn_t2p_rt_electron_path_ts_t2p_static_fn_88_4f105e69b3"
    global _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_88_4f105e69b3, unit_c81cdb2f98dd
    if not _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_88_4f105e69b3:
        from pcc_node_runtime.runtime.units.runtime_source import node_path_b18b561cee as unit_c81cdb2f98dd
        _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_88_4f105e69b3 = True
    with state._heap.frame(state, (local_t2p_l14211_2a4bb48970_0, local_t2p_l14212_2c3171230e_1, local_t2p_l14213_c6ac140cfd_2, local_t2p_l14214_389bb66a79_3, local_t2p_l14215_60aa0895ca_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l14211_2a4bb48970_0.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14215_60aa0895ca_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_c81cdb2f98dd.fn_t2p_rt_node_path_ts_jsNodePathCall_829___89096ce9c7(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_path_ts_dirnameValue_419_362ce61a69 = False
def fn_t2p_rt_electron_path_ts_dirnameValue_419_362ce61a69(state):
    "Generated function: fn_t2p_rt_electron_path_ts_dirnameValue_419_362ce61a69"
    global _linked_fn_t2p_rt_electron_path_ts_dirnameValue_419_362ce61a69, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_path_ts_dirnameValue_419_362ce61a69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_path_ts_dirnameValue_419_362ce61a69 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_path_ts_t2p_u7432705f727_dddd1e742c(state):
    "Generated function: fn_t2p_rt_electron_path_ts_t2p_u7432705f727_dddd1e742c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_electron_path_ts_dirnameValue_419_362ce61a69(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
