# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
from pcc_electron.runtime.units.runtime_source import electron_path_metadata_51428a3807 as unit_3f8271ac03cf
from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
from pcc_electron.runtime.units.public_source import clipboard_metadata_f7782c94e6 as unit_603878f45ffc
from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
from pcc_electron.runtime.units.runtime_source import electron_path_3c9189e9ca as unit_b3838d5bca5d
from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node
from pcc_web.runtime._program import _initialize as initialize_pcc_web
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5 = _Cell(value_1, True)
        state._global_roots.append(state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5)
        value_2 = _roots.keep(None)
        state.global_t2p_rt_electron_session_native_ts_method_f9265a4271 = _Cell(value_2, True)
        state._global_roots.append(state.global_t2p_rt_electron_session_native_ts_method_f9265a4271)
        value_3 = _roots.keep(None)
        state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2 = _Cell(value_3, True)
        state._global_roots.append(state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2)
        value_4 = _roots.keep(None)
        state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d = _Cell(value_4, True)
        state._global_roots.append(state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d)
        value_5 = _roots.keep(None)
        state.global_t2p_rt_electron_main_ts_active_3554____8fda046c2c = _Cell(value_5, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_ts_active_3554____8fda046c2c)
        value_6 = _roots.keep(None)
        state.global_t2p_rt_browser_replay_ts_installOperatio_6af78ff173 = _Cell(value_6, True)
        state._global_roots.append(state.global_t2p_rt_browser_replay_ts_installOperatio_6af78ff173)
        value_7 = _roots.keep(None)
        state.global_t2p_rt_browser_replay_ts_operationKeys_5_cae38a8986 = _Cell(value_7, True)
        state._global_roots.append(state.global_t2p_rt_browser_replay_ts_operationKeys_5_cae38a8986)
        value_8 = _roots.keep(None)
        state.global_t2p_rt_browser_replay_ts_serviceChannels_727e65aa6b = _Cell(value_8, True)
        state._global_roots.append(state.global_t2p_rt_browser_replay_ts_serviceChannels_727e65aa6b)
        value_9 = _roots.keep(None)
        state.global_t2p_rt_browser_replay_ts_bindHostService_e60b1e40ea = _Cell(value_9, True)
        state._global_roots.append(state.global_t2p_rt_browser_replay_ts_bindHostService_e60b1e40ea)
        value_10 = _roots.keep(None)
        state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989 = _Cell(value_10, True)
        state._global_roots.append(state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989)
        value_11 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_electron_path_ts_dirnameValue_419_2e1bd4044b = _Cell(value_11, True)
        state._global_roots.append(state.global_t2p_rt_electron_path_ts_dirnameValue_419_2e1bd4044b)
        value_12 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_t2p_u7432705f_b1a85b8df2(state)
        _roots.operands[-1].append(value_12)
        state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5.value = value_12
        value_13 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_t2p_u7_d0e8ad0066(state)
        _roots.operands[-1].append(value_13)
        state.global_t2p_rt_electron_session_native_ts_method_f9265a4271.value = value_13
        value_14 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_t2p_u7_7bb0f5ce1c(state)
        _roots.operands[-1].append(value_14)
        state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2.value = value_14
        value_15 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_t2p_u74327_a88828014d(state)
        _roots.operands[-1].append(value_15)
        state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d.value = value_15
        value_16 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_t2p_u7432705f727_6c2163631b(state)
        _roots.operands[-1].append(value_16)
        state.global_t2p_rt_electron_main_ts_active_3554____8fda046c2c.value = value_16
        value_17 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_07a01dcc74(state)
        _roots.operands[-1].append(value_17)
        state.global_t2p_rt_browser_replay_ts_installOperatio_6af78ff173.value = value_17
        value_18 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_2a35bb7f05(state)
        _roots.operands[-1].append(value_18)
        state.global_t2p_rt_browser_replay_ts_operationKeys_5_cae38a8986.value = value_18
        value_19 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_1606875bce(state)
        _roots.operands[-1].append(value_19)
        state.global_t2p_rt_browser_replay_ts_serviceChannels_727e65aa6b.value = value_19
        value_20 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_30afc311d4(state)
        _roots.operands[-1].append(value_20)
        state.global_t2p_rt_browser_replay_ts_bindHostService_e60b1e40ea.value = value_20
        value_21 = unit_3f8271ac03cf.fn_t2p_rt_electron_path_metadata_ts_t2p_u74_545c787a47(state)
        _roots.operands[-1].append(value_21)
        state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989.value = value_21
        value_22 = unit_b3838d5bca5d.fn_t2p_rt_electron_path_ts_t2p_u7432705f727_dddd1e742c(state)
        _roots.operands[-1].append(value_22)
        state.global_t2p_rt_electron_path_ts_dirnameValue_419_2e1bd4044b.value = value_22

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_electron.runtime" in state._packages: return
        if "pcc_electron.runtime" in state._package_errors: raise state._package_errors["pcc_electron.runtime"]
        initialize_pcc_js(state)
        initialize_pcc_node(state)
        initialize_pcc_web(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_electron.runtime"] = error
            raise
        state._packages.add("pcc_electron.runtime")

class Program:
    def __init__(self, context=None, *, entry_mode=None):
        self.context = _Context(False if entry_mode is None else entry_mode) if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        if entry_mode is not None and self.context._entry_mode != entry_mode: raise ValueError('context entry role differs')
        with self.context._lock:
            _initialize(self.context)

    def close(self):
        self.context.close()

    def __enter__(self):
        self.context._require_open()
        return self

    def __exit__(self, *ignored):
        self.close()

    def call(self, name, *args):
        state = self.context
        with state._lock:
            state._require_open()
            if name == "clipboardMethodAsync":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_603878f45ffc.fn_pcc_electron_semantics_clipboard_metadat_8e46ca2c7a(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "clipboardMethodCount":
                if len(args) != 0: raise TypeError('direct function argument count')
                try:
                    value = unit_603878f45ffc.fn_pcc_electron_semantics_clipboard_metadat_5759db68c0(state)
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "clipboardMethodLength":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_603878f45ffc.fn_pcc_electron_semantics_clipboard_metadat_dde32b9a83(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "clipboardMethodName":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_603878f45ffc.fn_pcc_electron_semantics_clipboard_metadat_0a313f4fc7(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "clipboardMethodSource":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_603878f45ffc.fn_pcc_electron_semantics_clipboard_metadat_ec822ac5d4(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            raise KeyError(name)

    def run(self):
        return None
