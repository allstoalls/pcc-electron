# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_4 as unit_129b7a1e05cc
from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_f as unit_26d83b3b3348
from pcc_electron.runtime.units.runtime_source import electron_main_process_14eaa25968 as unit_2c6c4e2fd794
from pcc_electron.runtime.units.runtime_source import electron_path_metadata_51428a3807 as unit_3f8271ac03cf
from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
from pcc_electron.runtime.units.public_source import clipboard_metadata_f7782c94e6 as unit_603878f45ffc
from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
from pcc_electron.runtime.units.runtime_source import electron_path_3c9189e9ca as unit_b3838d5bca5d
from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node_runtime
from pcc_web.runtime._program import _initialize as initialize_pcc_web
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global_t2p_rt_browser_program_ts_authorSheets_3_d879428121 = _Cell(value_1, True)
        state._global_roots.append(state.global_t2p_rt_browser_program_ts_authorSheets_3_d879428121)
        value_2 = _roots.keep(None)
        state.global_t2p_rt_browser_program_ts_indexScripts_4_575ec554ae = _Cell(value_2, True)
        state._global_roots.append(state.global_t2p_rt_browser_program_ts_indexScripts_4_575ec554ae)
        value_3 = _roots.keep(None)
        state.global_t2p_rt_browser_program_ts_scriptResource_d3d461a589 = _Cell(value_3, True)
        state._global_roots.append(state.global_t2p_rt_browser_program_ts_scriptResource_d3d461a589)
        value_4 = _roots.keep(None)
        state.global_t2p_rt_browser_program_ts_channels_17458_00bc3fc568 = _Cell(value_4, True)
        state._global_roots.append(state.global_t2p_rt_browser_program_ts_channels_17458_00bc3fc568)
        value_5 = _roots.keep(None)
        state.global_t2p_rt_browser_program_ts_documentSocket_9f3c7f87b2 = _Cell(value_5, True)
        state._global_roots.append(state.global_t2p_rt_browser_program_ts_documentSocket_9f3c7f87b2)
        value_6 = _roots.keep(None)
        state.global_t2p_rt_browser_program_ts_documentReques_5390871ca0 = _Cell(value_6, True)
        state._global_roots.append(state.global_t2p_rt_browser_program_ts_documentReques_5390871ca0)
        value_7 = _roots.keep(None)
        state.global_t2p_rt_electron_preload_ts_owners_776____7cdeea54b1 = _Cell(value_7, True)
        state._global_roots.append(state.global_t2p_rt_electron_preload_ts_owners_776____7cdeea54b1)
        value_8 = _roots.keep(None)
        state.global_t2p_rt_electron_session_native_ts_method_f9265a4271 = _Cell(value_8, True)
        state._global_roots.append(state.global_t2p_rt_electron_session_native_ts_method_f9265a4271)
        value_9 = _roots.keep(None)
        state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2 = _Cell(value_9, True)
        state._global_roots.append(state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2)
        value_10 = _roots.keep(None)
        state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d = _Cell(value_10, True)
        state._global_roots.append(state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d)
        value_11 = _roots.keep(_storage._zero_722c8d56560652())
        state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95 = _Cell(value_11, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95)
        value_12 = _roots.keep(None)
        state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12 = _Cell(value_12, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12)
        value_13 = _roots.keep(None)
        state.global_t2p_rt_browser_replay_ts_installOperatio_c494bbc3c2 = _Cell(value_13, True)
        state._global_roots.append(state.global_t2p_rt_browser_replay_ts_installOperatio_c494bbc3c2)
        value_14 = _roots.keep(None)
        state.global_t2p_rt_browser_replay_ts_operationKeys_7_92a46811e3 = _Cell(value_14, True)
        state._global_roots.append(state.global_t2p_rt_browser_replay_ts_operationKeys_7_92a46811e3)
        value_15 = _roots.keep(None)
        state.global_t2p_rt_browser_replay_ts_serviceChannels_b3e55c0494 = _Cell(value_15, True)
        state._global_roots.append(state.global_t2p_rt_browser_replay_ts_serviceChannels_b3e55c0494)
        value_16 = _roots.keep(None)
        state.global_t2p_rt_browser_replay_ts_bindHostService_8a9abd22d2 = _Cell(value_16, True)
        state._global_roots.append(state.global_t2p_rt_browser_replay_ts_bindHostService_8a9abd22d2)
        value_17 = _roots.keep('')
        state.global_t2p_rt_electron_main_globals_ts_wrapperT_1d9bad1ef7 = _Cell(value_17, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_globals_ts_wrapperT_1d9bad1ef7)
        value_18 = _roots.keep(_storage._zero_722c8d56560652())
        state.global_t2p_rt_electron_main_globals_ts_setTimeo_226dbc9240 = _Cell(value_18, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_globals_ts_setTimeo_226dbc9240)
        value_19 = _roots.keep(_storage._zero_722c8d56560652())
        state.global_t2p_rt_electron_main_globals_ts_setInter_b52ca0bfcf = _Cell(value_19, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_globals_ts_setInter_b52ca0bfcf)
        value_20 = _roots.keep(_storage._zero_722c8d56560652())
        state.global_t2p_rt_electron_main_globals_ts_setImmed_a13cabd224 = _Cell(value_20, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_globals_ts_setImmed_a13cabd224)
        value_21 = _roots.keep(None)
        state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989 = _Cell(value_21, True)
        state._global_roots.append(state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989)
        value_22 = _roots.keep(_storage._zero_722c8d56560652())
        state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b = _Cell(value_22, True)
        state._global_roots.append(state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b)
        value_23 = _roots.keep(_storage._zero_722c8d56560652())
        state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a = _Cell(value_23, True)
        state._global_roots.append(state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a)
        value_24 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_t2p_u7432705f7_7b6260de30(state)
        _roots.operands[-1].append(value_24)
        state.global_t2p_rt_browser_program_ts_authorSheets_3_d879428121.value = value_24
        value_25 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_t2p_u7432705f7_fa4be475e4(state)
        _roots.operands[-1].append(value_25)
        state.global_t2p_rt_browser_program_ts_indexScripts_4_575ec554ae.value = value_25
        value_26 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_t2p_u7432705f7_1593164636(state)
        _roots.operands[-1].append(value_26)
        state.global_t2p_rt_browser_program_ts_scriptResource_d3d461a589.value = value_26
        value_27 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_t2p_u7432705f7_4c162e1309(state)
        _roots.operands[-1].append(value_27)
        state.global_t2p_rt_browser_program_ts_channels_17458_00bc3fc568.value = value_27
        value_28 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_t2p_u7432705f7_4ac5ba2071(state)
        _roots.operands[-1].append(value_28)
        state.global_t2p_rt_browser_program_ts_documentSocket_9f3c7f87b2.value = value_28
        value_29 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_t2p_u7432705f7_701adba680(state)
        _roots.operands[-1].append(value_29)
        state.global_t2p_rt_browser_program_ts_documentReques_5390871ca0.value = value_29
        value_30 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_t2p_u7432705f_f061121764(state)
        _roots.operands[-1].append(value_30)
        state.global_t2p_rt_electron_preload_ts_owners_776____7cdeea54b1.value = value_30
        value_31 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_t2p_u7_d0e8ad0066(state)
        _roots.operands[-1].append(value_31)
        state.global_t2p_rt_electron_session_native_ts_method_f9265a4271.value = value_31
        value_32 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_t2p_u7_7bb0f5ce1c(state)
        _roots.operands[-1].append(value_32)
        state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2.value = value_32
        value_33 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_t2p_u74327_a88828014d(state)
        _roots.operands[-1].append(value_33)
        state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d.value = value_33
        value_34 = unit_2c6c4e2fd794.fn_t2p_rt_electron_main_process_ts_t2p_u743_7a106f82bf(state)
        _roots.operands[-1].append(value_34)
        state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95.value = value_34
        value_35 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_t2p_u7432705f727_9ed0c03577(state)
        _roots.operands[-1].append(value_35)
        state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.value = value_35
        value_36 = unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_8d996bebd6(state)
        _roots.operands[-1].append(value_36)
        state.global_t2p_rt_browser_replay_ts_installOperatio_c494bbc3c2.value = value_36
        value_37 = unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_491ad09d0b(state)
        _roots.operands[-1].append(value_37)
        state.global_t2p_rt_browser_replay_ts_operationKeys_7_92a46811e3.value = value_37
        value_38 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_de594f3382(state)
        _roots.operands[-1].append(value_38)
        state.global_t2p_rt_browser_replay_ts_serviceChannels_b3e55c0494.value = value_38
        value_39 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_e792137d09(state)
        _roots.operands[-1].append(value_39)
        state.global_t2p_rt_browser_replay_ts_bindHostService_8a9abd22d2.value = value_39
        value_40 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_t2p_u743_177cd78bcc(state)
        state.global_t2p_rt_electron_main_globals_ts_wrapperT_1d9bad1ef7.value = value_40
        value_41 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_t2p_u743_88ac243dca(state)
        _roots.operands[-1].append(value_41)
        state.global_t2p_rt_electron_main_globals_ts_setTimeo_226dbc9240.value = value_41
        value_42 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_t2p_u743_f76a28b7eb(state)
        _roots.operands[-1].append(value_42)
        state.global_t2p_rt_electron_main_globals_ts_setInter_b52ca0bfcf.value = value_42
        value_43 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_t2p_u743_0d3b6e1be8(state)
        _roots.operands[-1].append(value_43)
        state.global_t2p_rt_electron_main_globals_ts_setImmed_a13cabd224.value = value_43
        value_44 = unit_3f8271ac03cf.fn_t2p_rt_electron_path_metadata_ts_t2p_u74_545c787a47(state)
        _roots.operands[-1].append(value_44)
        state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989.value = value_44
        value_45 = unit_b3838d5bca5d.fn_t2p_rt_electron_path_ts_t2p_u7432705f727_227bff77b5(state)
        _roots.operands[-1].append(value_45)
        state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.value = value_45
        value_46 = unit_b3838d5bca5d.fn_t2p_rt_electron_path_ts_t2p_u7432705f727_6544b336fc(state)
        _roots.operands[-1].append(value_46)
        state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a.value = value_46

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_electron.runtime" in state._packages: return
        if "pcc_electron.runtime" in state._package_errors: raise state._package_errors["pcc_electron.runtime"]
        initialize_pcc_js(state)
        initialize_pcc_node_runtime(state)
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
