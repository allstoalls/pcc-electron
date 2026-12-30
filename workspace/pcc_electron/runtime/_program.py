# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
from pcc_electron.runtime.units.runtime_source import electron_main_process_14eaa25968 as unit_2c6c4e2fd794
from pcc_electron.runtime.units.runtime_source import electron_path_metadata_51428a3807 as unit_3f8271ac03cf
from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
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
        state.global_t2p_rt_browser_program_ts_authorSheets_3_b78ff8f416 = _Cell(value_1, True)
        state._global_roots.append(state.global_t2p_rt_browser_program_ts_authorSheets_3_b78ff8f416)
        value_2 = _roots.keep(None)
        state.global_t2p_rt_browser_program_ts_indexScripts_4_287fb4c923 = _Cell(value_2, True)
        state._global_roots.append(state.global_t2p_rt_browser_program_ts_indexScripts_4_287fb4c923)
        value_3 = _roots.keep(None)
        state.global_t2p_rt_browser_program_ts_scriptResource_58de207133 = _Cell(value_3, True)
        state._global_roots.append(state.global_t2p_rt_browser_program_ts_scriptResource_58de207133)
        value_4 = _roots.keep(None)
        state.global_t2p_rt_browser_program_ts_channels_17354_b0c03ae8f2 = _Cell(value_4, True)
        state._global_roots.append(state.global_t2p_rt_browser_program_ts_channels_17354_b0c03ae8f2)
        value_5 = _roots.keep(None)
        state.global_t2p_rt_browser_program_ts_documentSocket_be9f2c42a1 = _Cell(value_5, True)
        state._global_roots.append(state.global_t2p_rt_browser_program_ts_documentSocket_be9f2c42a1)
        value_6 = _roots.keep(None)
        state.global_t2p_rt_browser_program_ts_documentReques_60f22e4fcd = _Cell(value_6, True)
        state._global_roots.append(state.global_t2p_rt_browser_program_ts_documentReques_60f22e4fcd)
        value_7 = _roots.keep(None)
        state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5 = _Cell(value_7, True)
        state._global_roots.append(state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5)
        value_8 = _roots.keep(None)
        state.global_t2p_rt_electron_session_native_ts_method_f9265a4271 = _Cell(value_8, True)
        state._global_roots.append(state.global_t2p_rt_electron_session_native_ts_method_f9265a4271)
        value_9 = _roots.keep(None)
        state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2 = _Cell(value_9, True)
        state._global_roots.append(state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2)
        value_10 = _roots.keep(None)
        state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d = _Cell(value_10, True)
        state._global_roots.append(state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d)
        value_11 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95 = _Cell(value_11, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95)
        value_12 = _roots.keep(None)
        state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12 = _Cell(value_12, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12)
        value_13 = _roots.keep(None)
        state.global_t2p_rt_browser_replay_ts_installOperatio_8cf7e77015 = _Cell(value_13, True)
        state._global_roots.append(state.global_t2p_rt_browser_replay_ts_installOperatio_8cf7e77015)
        value_14 = _roots.keep(None)
        state.global_t2p_rt_browser_replay_ts_operationKeys_6_d1f6aaf4bb = _Cell(value_14, True)
        state._global_roots.append(state.global_t2p_rt_browser_replay_ts_operationKeys_6_d1f6aaf4bb)
        value_15 = _roots.keep(None)
        state.global_t2p_rt_browser_replay_ts_serviceChannels_fc96c11dd1 = _Cell(value_15, True)
        state._global_roots.append(state.global_t2p_rt_browser_replay_ts_serviceChannels_fc96c11dd1)
        value_16 = _roots.keep(None)
        state.global_t2p_rt_browser_replay_ts_bindHostService_6a1a807f9a = _Cell(value_16, True)
        state._global_roots.append(state.global_t2p_rt_browser_replay_ts_bindHostService_6a1a807f9a)
        value_17 = _roots.keep('')
        state.global_t2p_rt_electron_main_globals_ts_wrapperT_c39f181136 = _Cell(value_17, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_globals_ts_wrapperT_c39f181136)
        value_18 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_electron_main_globals_ts_setTimeo_88f072a41a = _Cell(value_18, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_globals_ts_setTimeo_88f072a41a)
        value_19 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_electron_main_globals_ts_setInter_c7a5f09170 = _Cell(value_19, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_globals_ts_setInter_c7a5f09170)
        value_20 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_electron_main_globals_ts_setImmed_a7182797a5 = _Cell(value_20, True)
        state._global_roots.append(state.global_t2p_rt_electron_main_globals_ts_setImmed_a7182797a5)
        value_21 = _roots.keep(None)
        state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989 = _Cell(value_21, True)
        state._global_roots.append(state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989)
        value_22 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b = _Cell(value_22, True)
        state._global_roots.append(state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b)
        value_23 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a = _Cell(value_23, True)
        state._global_roots.append(state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a)
        value_24 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_authorSheets_3_7f1496e85c(state)
        _roots.operands[-1].append(value_24)
        state.global_t2p_rt_browser_program_ts_authorSheets_3_b78ff8f416.value = value_24
        value_25 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_indexScripts_4_e14172e7b1(state)
        _roots.operands[-1].append(value_25)
        state.global_t2p_rt_browser_program_ts_indexScripts_4_287fb4c923.value = value_25
        value_26 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_scriptResource_3f4759ad40(state)
        _roots.operands[-1].append(value_26)
        state.global_t2p_rt_browser_program_ts_scriptResource_58de207133.value = value_26
        value_27 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_channels_17354_f07cd12a52(state)
        _roots.operands[-1].append(value_27)
        state.global_t2p_rt_browser_program_ts_channels_17354_b0c03ae8f2.value = value_27
        value_28 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_documentSocket_410561da4b(state)
        _roots.operands[-1].append(value_28)
        state.global_t2p_rt_browser_program_ts_documentSocket_be9f2c42a1.value = value_28
        value_29 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_documentReques_f85b0e1f2b(state)
        _roots.operands[-1].append(value_29)
        state.global_t2p_rt_browser_program_ts_documentReques_60f22e4fcd.value = value_29
        value_30 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_owners_727____13dd62cc2e(state)
        _roots.operands[-1].append(value_30)
        state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5.value = value_30
        value_31 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_method_8fed5dafd3(state)
        _roots.operands[-1].append(value_31)
        state.global_t2p_rt_electron_session_native_ts_method_f9265a4271.value = value_31
        value_32 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_proper_309a30b043(state)
        _roots.operands[-1].append(value_32)
        state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2.value = value_32
        value_33 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_methods_43_1d05240bdf(state)
        _roots.operands[-1].append(value_33)
        state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d.value = value_33
        value_34 = unit_2c6c4e2fd794.fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad(state)
        _roots.operands[-1].append(value_34)
        state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95.value = value_34
        value_35 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_active_3755___in_fb9dd6067a(state)
        _roots.operands[-1].append(value_35)
        state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.value = value_35
        value_36 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_installOperatio_69eea6cd29(state)
        _roots.operands[-1].append(value_36)
        state.global_t2p_rt_browser_replay_ts_installOperatio_8cf7e77015.value = value_36
        value_37 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_operationKeys_6_5c789c3d1e(state)
        _roots.operands[-1].append(value_37)
        state.global_t2p_rt_browser_replay_ts_operationKeys_6_d1f6aaf4bb.value = value_37
        value_38 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_serviceChannels_3da2151af8(state)
        _roots.operands[-1].append(value_38)
        state.global_t2p_rt_browser_replay_ts_serviceChannels_fc96c11dd1.value = value_38
        value_39 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_bindHostService_5aeefdce95(state)
        _roots.operands[-1].append(value_39)
        state.global_t2p_rt_browser_replay_ts_bindHostService_6a1a807f9a.value = value_39
        value_40 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_wrapperT_784110a6a0(state)
        state.global_t2p_rt_electron_main_globals_ts_wrapperT_c39f181136.value = value_40
        value_41 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_setTimeo_d8f259e703(state)
        _roots.operands[-1].append(value_41)
        state.global_t2p_rt_electron_main_globals_ts_setTimeo_88f072a41a.value = value_41
        value_42 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_setInter_4145078bda(state)
        _roots.operands[-1].append(value_42)
        state.global_t2p_rt_electron_main_globals_ts_setInter_c7a5f09170.value = value_42
        value_43 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_setImmed_c5ad4770ee(state)
        _roots.operands[-1].append(value_43)
        state.global_t2p_rt_electron_main_globals_ts_setImmed_a7182797a5.value = value_43
        value_44 = unit_3f8271ac03cf.fn_t2p_rt_electron_path_metadata_ts_electro_575fcff847(state)
        _roots.operands[-1].append(value_44)
        state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989.value = value_44
        value_45 = unit_b3838d5bca5d.fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c(state)
        _roots.operands[-1].append(value_45)
        state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.value = value_45
        value_46 = unit_b3838d5bca5d.fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c(state)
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
            raise KeyError(name)

    def run(self):
        return None
