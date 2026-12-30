# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_main_ts_JsMainHost_2792__f9a3f83897(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d61696e5f7473_s4a734d61696e486f73745f32373932"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_appPath_c11bf2dde5(self):
        return self._cell(0)

    @property
    def _slot_platform_d294fcce0c(self):
        return self._cell(1)

    @property
    def _slot_create_fa8847b0c3(self):
        return self._cell(2)

    @property
    def _slot_load_0cf67fc72b(self):
        return self._cell(3)

    @property
    def _slot_show_1c6333509d(self):
        return self._cell(4)

    @property
    def _slot_destroy_6f61ec5c7a(self):
        return self._cell(5)

    @property
    def _slot_isDestroyed_cea9677e91(self):
        return self._cell(6)

class Type_t2p_rt_electron_main_ts_JsMainWindow_302_7ca6150840(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d61696e5f7473_s4a734d61696e57696e646f775f33303237"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_handle_c2a116aa91(self):
        return self._cell(1)

    @property
    def _slot_contents_d1b2a59fbe(self):
        return self._cell(2)

    @property
    def _slot_frame_9dff50df08(self):
        return self._cell(3)

    @property
    def _slot_closed_c3eefb58d7(self):
        return self._cell(4)

    @property
    def _slot_close_310ff20014(self):
        return self._cell(5)

    @property
    def _slot_navigate_d0cda6559b(self):
        return self._cell(6)

    @property
    def _slot_open_2348f99874(self):
        return self._cell(7)

    @property
    def _slot_renderers_b36d435b64(self):
        return self._cell(8)

class Type_t2p_rt_electron_main_ts_JsElectronMain_3_376399bd52(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d61696e5f7473_s4a73456c656374726f6e4d61696e5f33323038"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16, field17, field18, field19, field20, field21, field22, field23):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16, field17, field18, field19, field20, field21, field22, field23]
        self._addressed = 0

    @property
    def _slot_global_8001c27439(self):
        return self._cell(0)

    @property
    def _slot_app_a172cedcae(self):
        return self._cell(1)

    @property
    def _slot_BrowserWindow_d16bb19b59(self):
        return self._cell(2)

    @property
    def _slot_process_19ed40bf62(self):
        return self._cell(3)

    @property
    def _slot_paths_504dbd7ea9(self):
        return self._cell(4)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(5)

    @property
    def _slot_ipc_18640e38f2(self):
        return self._cell(6)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(7)

    @property
    def _slot_windows_340d600392(self):
        return self._cell(8)

    @property
    def _slot_clipboard_a78c946754(self):
        return self._cell(9)

    @property
    def _slot_dialog_6940189433(self):
        return self._cell(10)

    @property
    def _slot_protocol_2ea88c7a30(self):
        return self._cell(11)

    @property
    def _slot_session_3f3af1eceb(self):
        return self._cell(12)

    @property
    def _slot_preferences_bca6842420(self):
        return self._cell(13)

    @property
    def _slot_shell_ce635c4eab(self):
        return self._cell(14)

    @property
    def _slot_randomUUID_23cc52720b(self):
        return self._cell(15)

    @property
    def _slot_menu_398991009d(self):
        return self._cell(16)

    @property
    def _slot_power_07d715edb6(self):
        return self._cell(17)

    @property
    def _slot_images_21b2eed1e3(self):
        return self._cell(18)

    @property
    def _slot_tray_ad9a0cab12(self):
        return self._cell(19)

    @property
    def _slot_theme_3cb8201e7f(self):
        return self._cell(20)

    @property
    def _slot_nativeEvents_21fb0d05b9(self):
        return self._cell(21)

    @property
    def _slot_transitions_d1d99c54cf(self):
        return self._cell(22)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(23)

_linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba = False
def fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
    global _linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba, unit_978244ecfe9e, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba = True
    try:
        value_3 = local_t2p_l1_135d58562b_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[23].get() if value_4._addressed & (1 << 23) else value_4._fields[23])
        value_6 = not (value_5)
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron main owner is retired", True)
            raise _Return(value_7)
        else:
            pass
        value_8 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12
        value_8 = value_8._value if not value_8._state else value_8.get()
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = local_t2p_l1_135d58562b_0
        value_11 = value_9.capacity
        try:
            value_9.cells.append(_Cell(value_10))
            value_12 = len(value_9.cells)
            value_9.capacity = value_11 if value_12 <= value_11 else max(value_12, max(1, value_11 * 2))
            if value_9.capacity != value_11:
                value_9.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_13 = None
        try:
            try:
                value_15 = local_t2p_l1_135d58562b_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                value_18 = local_t2p_l1_135d58562b_0
                value_19 = _Cell(value_18)
                value_20 = local_t2p_l2_2f5406a576_1
                value_21 = _Cell(value_20)
                def value_22(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8(state, capture0, capture1)
                    def clone():
                        value_23 = capture0._value if not capture0._state else capture0.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture1._value if not capture1._state else capture1.get()
                        value_26 = value_25.clone() if value_25 is not None else None
                        value_27 = _Cell(value_26)
                        return value_22(value_24, value_27)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8), (state, capture0, capture1,))
                value_28 = value_22(value_19, value_21)
                value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsWithIsolatedGlobal_1_7be883eb74(state, value_17, value_28, True)
                raise _Return(value_29)
            except _Thrown as value_14:
                raise
        except BaseException as value_14:
            value_13 = value_14
        if not isinstance(value_13, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_13):
                    value_30 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12
                    value_30 = value_30._value if not value_30._state else value_30.get()
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = len(value_31.cells)
                    value_33 = int(value_32) & ((1 << 64) - 1)
                    value_34 = value_33 > 0
                    if value_34:
                        value_35 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12
                        value_35 = value_35._value if not value_35._state else value_35.get()
                        value_36 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12
                        value_36 = value_36._value if not value_36._state else value_36.get()
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36._value if not value_36._state else value_36.get()
                        value_38 = len(value_37.cells)
                        value_39 = int(value_38) & ((1 << 64) - 1)
                        value_40 = value_39 - 1
                        value_41 = int(value_40) & ((1 << 64) - 1)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_42 = value_35._value if not value_35._state else value_35.get()
                        if value_41 < 0 or value_41 > len(value_42.cells):
                            raise PortableFault(1, None)
                        for value_43 in value_42.cells[value_41:]:
                            value_43.clear()
                        del value_42.cells[value_41:]
                    else:
                        pass
            except BaseException as value_14:
                value_13 = value_14
        if value_13 is not None:
            raise value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainPr_5676a21b75 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainPr_5676a21b75(state):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainPr_5676a21b75"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainPr_5676a21b75, unit_2c6c4e2fd794
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainPr_5676a21b75:
        from pcc_electron.runtime.units.runtime_source import electron_main_process_14eaa25968 as unit_2c6c4e2fd794
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainPr_5676a21b75 = True
    try:
        value_1 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12
        value_1 = value_1._value if not value_1._state else value_1.get()
        if value_1 is None:
            raise PortableFault(1, None)
        value_2 = value_1._value if not value_1._state else value_1.get()
        value_3 = len(value_2.cells)
        value_4 = int(value_3) & ((1 << 64) - 1)
        value_5 = float(value_4)
        value_6 = value_5 == 0.0
        if value_6:
            value_7 = unit_2c6c4e2fd794.fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90(state)
            return value_7
        else:
            pass
        value_8 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12
        value_8 = value_8._value if not value_8._state else value_8.get()
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12
        value_10 = value_10._value if not value_10._state else value_10.get()
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 - 1.0
        value_16 = value_15
        if math.isnan(value_16):
            value_16 = 0
        elif math.isinf(value_16):
            value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
        else:
            value_16 = int(value_16)
        value_17 = int(value_16) & ((1 << 64) - 1)
        if value_17 < 0 or value_17 >= len(value_9.cells):
            raise PortableFault(1, None)
        value_18 = value_9.cells[value_17]
        value_18 = value_18._value if not value_18._state else value_18.get()
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364(state, local_t2p_l3_4724bf89c3_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364 = True
    try:
        value_2 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12
        value_2 = value_2._value if not value_2._state else value_2.get()
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = len(value_3.cells)
        value_5 = int(value_4) & ((1 << 64) - 1)
        value_6 = float(value_5)
        value_7 = value_6 == 0.0
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: main native import requires its explicit active owner", True)
            return value_8
        else:
            pass
        value_9 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12
        value_9 = value_9._value if not value_9._state else value_9.get()
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12
        value_11 = value_11._value if not value_11._state else value_11.get()
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_15 - 1.0
        value_17 = value_16
        if math.isnan(value_17):
            value_17 = 0
        elif math.isinf(value_17):
            value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
        else:
            value_17 = int(value_17)
        value_18 = int(value_17) & ((1 << 64) - 1)
        if value_18 < 0 or value_18 >= len(value_10.cells):
            raise PortableFault(1, None)
        value_19 = value_10.cells[value_18]
        value_19 = value_19._value if not value_19._state else value_19.get()
        local_t2p_l4_683efe3e44_19 = value_19
        value_21 = local_t2p_l3_4724bf89c3_0
        value_22 = value_21 == "app"
        if value_22:
            value_23 = local_t2p_l4_683efe3e44_19
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
            return value_25
        else:
            pass
        value_26 = local_t2p_l3_4724bf89c3_0
        value_27 = value_26 == "BrowserWindow"
        if value_27:
            value_28 = local_t2p_l4_683efe3e44_19
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
            return value_30
        else:
            pass
        value_31 = local_t2p_l3_4724bf89c3_0
        value_32 = value_31 == "ipcMain"
        if value_32:
            value_33 = local_t2p_l4_683efe3e44_19
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[6].get() if value_34._addressed & (1 << 6) else value_34._fields[6])
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
            return value_37
        else:
            pass
        value_38 = local_t2p_l3_4724bf89c3_0
        value_39 = value_38 == "nativeTheme"
        if value_39:
            value_40 = local_t2p_l4_683efe3e44_19
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = (value_41._fields[7].get() if value_41._addressed & (1 << 7) else value_41._fields[7])
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
            value_45 = value_44 != "darwin"
            if value_45:
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: nativeTheme requires its selected platform profile", True)
                return value_46
            else:
                pass
            value_47 = local_t2p_l4_683efe3e44_19
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = (value_48._fields[20].get() if value_48._addressed & (1 << 20) else value_48._fields[20])
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
            return value_51
        else:
            pass
        value_52 = local_t2p_l3_4724bf89c3_0
        value_53 = value_52 == "nativeImage"
        value_54 = value_53
        if not value_53:
            value_55 = local_t2p_l3_4724bf89c3_0
            value_56 = value_55 == "Tray"
            value_54 = value_56
        if value_54:
            value_57 = local_t2p_l4_683efe3e44_19
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = (value_58._fields[7].get() if value_58._addressed & (1 << 7) else value_58._fields[7])
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
            value_62 = value_61 != "darwin"
            if value_62:
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: nativeImage/Tray need their selected Darwin profile", True)
                return value_63
            else:
                pass
            value_64 = local_t2p_l3_4724bf89c3_0
            value_65 = value_64 == "Tray"
            if value_65:
                value_67 = local_t2p_l4_683efe3e44_19
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = (value_68._fields[19].get() if value_68._addressed & (1 << 19) else value_68._fields[19])
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                value_66 = value_71
            else:
                value_72 = local_t2p_l4_683efe3e44_19
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = (value_73._fields[18].get() if value_73._addressed & (1 << 18) else value_73._fields[18])
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74._value if not value_74._state else value_74.get()
                value_76 = (value_75._fields[0].get() if value_75._addressed & (1 << 0) else value_75._fields[0])
                value_66 = value_76
            return value_66
        else:
            pass
        value_77 = local_t2p_l3_4724bf89c3_0
        value_78 = value_77 == "powerMonitor"
        if value_78:
            value_79 = local_t2p_l4_683efe3e44_19
            if value_79 is None:
                raise PortableFault(1, None)
            value_80 = value_79._value if not value_79._state else value_79.get()
            value_81 = (value_80._fields[7].get() if value_80._addressed & (1 << 7) else value_80._fields[7])
            if value_81 is None:
                raise PortableFault(1, None)
            value_82 = value_81._value if not value_81._state else value_81.get()
            value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
            value_84 = value_83 != "darwin"
            if value_84:
                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron powerMonitor needs its selected Darwin profile", True)
                return value_85
            else:
                pass
            value_86 = local_t2p_l4_683efe3e44_19
            if value_86 is None:
                raise PortableFault(1, None)
            value_87 = value_86._value if not value_86._state else value_86.get()
            value_88 = (value_87._fields[17].get() if value_87._addressed & (1 << 17) else value_87._fields[17])
            if value_88 is None:
                raise PortableFault(1, None)
            value_89 = value_88._value if not value_88._state else value_88.get()
            value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
            return value_90
        else:
            pass
        value_91 = local_t2p_l3_4724bf89c3_0
        value_92 = value_91 == "session"
        value_93 = value_92
        if not value_92:
            value_94 = local_t2p_l3_4724bf89c3_0
            value_95 = value_94 == "systemPreferences"
            value_93 = value_95
        if value_93:
            value_96 = local_t2p_l4_683efe3e44_19
            if value_96 is None:
                raise PortableFault(1, None)
            value_97 = value_96._value if not value_96._state else value_96.get()
            value_98 = (value_97._fields[7].get() if value_97._addressed & (1 << 7) else value_97._fields[7])
            if value_98 is None:
                raise PortableFault(1, None)
            value_99 = value_98._value if not value_98._state else value_98.get()
            value_100 = (value_99._fields[1].get() if value_99._addressed & (1 << 1) else value_99._fields[1])
            value_101 = value_100 != "darwin"
            if value_101:
                value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron session bindings require their selected Darwin profile", True)
                return value_102
            else:
                pass
            value_103 = local_t2p_l3_4724bf89c3_0
            value_104 = value_103 == "session"
            if value_104:
                value_106 = local_t2p_l4_683efe3e44_19
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106._value if not value_106._state else value_106.get()
                value_108 = (value_107._fields[12].get() if value_107._addressed & (1 << 12) else value_107._fields[12])
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108._value if not value_108._state else value_108.get()
                value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                value_105 = value_110
            else:
                value_111 = local_t2p_l4_683efe3e44_19
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111._value if not value_111._state else value_111.get()
                value_113 = (value_112._fields[13].get() if value_112._addressed & (1 << 13) else value_112._fields[13])
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113._value if not value_113._state else value_113.get()
                value_115 = (value_114._fields[0].get() if value_114._addressed & (1 << 0) else value_114._fields[0])
                value_105 = value_115
            return value_105
        else:
            pass
        value_116 = local_t2p_l3_4724bf89c3_0
        value_117 = value_116 == "randomUUID"
        if value_117:
            value_118 = local_t2p_l4_683efe3e44_19
            if value_118 is None:
                raise PortableFault(1, None)
            value_119 = value_118._value if not value_118._state else value_118.get()
            value_120 = (value_119._fields[15].get() if value_119._addressed & (1 << 15) else value_119._fields[15])
            return value_120
        else:
            pass
        value_121 = local_t2p_l3_4724bf89c3_0
        value_122 = value_121 == "shell"
        if value_122:
            value_123 = local_t2p_l4_683efe3e44_19
            if value_123 is None:
                raise PortableFault(1, None)
            value_124 = value_123._value if not value_123._state else value_123.get()
            value_125 = (value_124._fields[7].get() if value_124._addressed & (1 << 7) else value_124._fields[7])
            if value_125 is None:
                raise PortableFault(1, None)
            value_126 = value_125._value if not value_125._state else value_125.get()
            value_127 = (value_126._fields[1].get() if value_126._addressed & (1 << 1) else value_126._fields[1])
            value_128 = value_127 != "darwin"
            if value_128:
                value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron shell requires its selected Darwin profile", True)
                return value_129
            else:
                pass
            value_130 = local_t2p_l4_683efe3e44_19
            if value_130 is None:
                raise PortableFault(1, None)
            value_131 = value_130._value if not value_130._state else value_130.get()
            value_132 = (value_131._fields[14].get() if value_131._addressed & (1 << 14) else value_131._fields[14])
            if value_132 is None:
                raise PortableFault(1, None)
            value_133 = value_132._value if not value_132._state else value_132.get()
            value_134 = (value_133._fields[0].get() if value_133._addressed & (1 << 0) else value_133._fields[0])
            return value_134
        else:
            pass
        value_135 = local_t2p_l3_4724bf89c3_0
        value_136 = value_135 == "protocol"
        if value_136:
            value_137 = local_t2p_l4_683efe3e44_19
            if value_137 is None:
                raise PortableFault(1, None)
            value_138 = value_137._value if not value_137._state else value_137.get()
            value_139 = (value_138._fields[7].get() if value_138._addressed & (1 << 7) else value_138._fields[7])
            if value_139 is None:
                raise PortableFault(1, None)
            value_140 = value_139._value if not value_139._state else value_139.get()
            value_141 = (value_140._fields[1].get() if value_140._addressed & (1 << 1) else value_140._fields[1])
            value_142 = value_141 != "darwin"
            if value_142:
                value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron protocol requires its selected platform profile", True)
                return value_143
            else:
                pass
            value_144 = local_t2p_l4_683efe3e44_19
            if value_144 is None:
                raise PortableFault(1, None)
            value_145 = value_144._value if not value_144._state else value_144.get()
            value_146 = (value_145._fields[11].get() if value_145._addressed & (1 << 11) else value_145._fields[11])
            if value_146 is None:
                raise PortableFault(1, None)
            value_147 = value_146._value if not value_146._state else value_146.get()
            value_148 = (value_147._fields[0].get() if value_147._addressed & (1 << 0) else value_147._fields[0])
            return value_148
        else:
            pass
        value_149 = local_t2p_l3_4724bf89c3_0
        value_150 = value_149 == "dialog"
        if value_150:
            value_151 = local_t2p_l4_683efe3e44_19
            if value_151 is None:
                raise PortableFault(1, None)
            value_152 = value_151._value if not value_151._state else value_151.get()
            value_153 = (value_152._fields[10].get() if value_152._addressed & (1 << 10) else value_152._fields[10])
            if value_153 is None:
                raise PortableFault(1, None)
            value_154 = value_153._value if not value_153._state else value_153.get()
            value_155 = (value_154._fields[0].get() if value_154._addressed & (1 << 0) else value_154._fields[0])
            return value_155
        else:
            pass
        value_156 = local_t2p_l3_4724bf89c3_0
        value_157 = value_156 == "Menu"
        value_158 = value_157
        if not value_157:
            value_159 = local_t2p_l3_4724bf89c3_0
            value_160 = value_159 == "MenuItem"
            value_158 = value_160
        if value_158:
            value_161 = local_t2p_l4_683efe3e44_19
            if value_161 is None:
                raise PortableFault(1, None)
            value_162 = value_161._value if not value_161._state else value_161.get()
            value_163 = (value_162._fields[7].get() if value_162._addressed & (1 << 7) else value_162._fields[7])
            if value_163 is None:
                raise PortableFault(1, None)
            value_164 = value_163._value if not value_163._state else value_163.get()
            value_165 = (value_164._fields[1].get() if value_164._addressed & (1 << 1) else value_164._fields[1])
            value_166 = value_165 != "darwin"
            if value_166:
                value_167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron Menu needs its selected Darwin profile", True)
                return value_167
            else:
                pass
            value_168 = local_t2p_l3_4724bf89c3_0
            value_169 = value_168 == "Menu"
            if value_169:
                value_171 = local_t2p_l4_683efe3e44_19
                if value_171 is None:
                    raise PortableFault(1, None)
                value_172 = value_171._value if not value_171._state else value_171.get()
                value_173 = (value_172._fields[16].get() if value_172._addressed & (1 << 16) else value_172._fields[16])
                if value_173 is None:
                    raise PortableFault(1, None)
                value_174 = value_173._value if not value_173._state else value_173.get()
                value_175 = (value_174._fields[1].get() if value_174._addressed & (1 << 1) else value_174._fields[1])
                value_170 = value_175
            else:
                value_176 = local_t2p_l4_683efe3e44_19
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176._value if not value_176._state else value_176.get()
                value_178 = (value_177._fields[16].get() if value_177._addressed & (1 << 16) else value_177._fields[16])
                if value_178 is None:
                    raise PortableFault(1, None)
                value_179 = value_178._value if not value_178._state else value_178.get()
                value_180 = (value_179._fields[2].get() if value_179._addressed & (1 << 2) else value_179._fields[2])
                value_170 = value_180
            return value_170
        else:
            pass
        value_181 = local_t2p_l3_4724bf89c3_0
        value_182 = value_181 == "clipboard"
        if value_182:
            value_183 = local_t2p_l4_683efe3e44_19
            if value_183 is None:
                raise PortableFault(1, None)
            value_184 = value_183._value if not value_183._state else value_183.get()
            value_185 = (value_184._fields[7].get() if value_184._addressed & (1 << 7) else value_184._fields[7])
            if value_185 is None:
                raise PortableFault(1, None)
            value_186 = value_185._value if not value_185._state else value_185.get()
            value_187 = (value_186._fields[1].get() if value_186._addressed & (1 << 1) else value_186._fields[1])
            value_188 = value_187 != "darwin"
            if value_188:
                value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron clipboard needs its selected platform profile", True)
                return value_189
            else:
                pass
            value_190 = local_t2p_l4_683efe3e44_19
            if value_190 is None:
                raise PortableFault(1, None)
            value_191 = value_190._value if not value_190._state else value_190.get()
            value_192 = (value_191._fields[9].get() if value_191._addressed & (1 << 9) else value_191._fields[9])
            if value_192 is None:
                raise PortableFault(1, None)
            value_193 = value_192._value if not value_192._state else value_192.get()
            value_194 = (value_193._fields[0].get() if value_193._addressed & (1 << 0) else value_193._fields[0])
            return value_194
        else:
            pass
        value_195 = local_t2p_l3_4724bf89c3_0
        value_196 = value_195 == "process"
        if value_196:
            value_197 = local_t2p_l4_683efe3e44_19
            if value_197 is None:
                raise PortableFault(1, None)
            value_198 = value_197._value if not value_197._state else value_197.get()
            value_199 = (value_198._fields[3].get() if value_198._addressed & (1 << 3) else value_198._fields[3])
            return value_199
        else:
            pass
        value_200 = local_t2p_l3_4724bf89c3_0
        value_201 = value_200 == "resolve"
        if value_201:
            value_202 = local_t2p_l4_683efe3e44_19
            if value_202 is None:
                raise PortableFault(1, None)
            value_203 = value_202._value if not value_202._state else value_202.get()
            value_204 = (value_203._fields[4].get() if value_203._addressed & (1 << 4) else value_203._fields[4])
            if value_204 is None:
                raise PortableFault(1, None)
            value_205 = value_204._value if not value_204._state else value_204.get()
            value_206 = (value_205._fields[1].get() if value_205._addressed & (1 << 1) else value_205._fields[1])
            return value_206
        else:
            pass
        value_207 = local_t2p_l3_4724bf89c3_0
        value_208 = value_207 == "extname"
        if value_208:
            value_209 = local_t2p_l4_683efe3e44_19
            if value_209 is None:
                raise PortableFault(1, None)
            value_210 = value_209._value if not value_209._state else value_209.get()
            value_211 = (value_210._fields[4].get() if value_210._addressed & (1 << 4) else value_210._fields[4])
            if value_211 is None:
                raise PortableFault(1, None)
            value_212 = value_211._value if not value_211._state else value_211.get()
            value_213 = (value_212._fields[2].get() if value_212._addressed & (1 << 2) else value_212._fields[2])
            return value_213
        else:
            pass
        value_214 = local_t2p_l3_4724bf89c3_0
        value_215 = value_214 == "sep"
        if value_215:
            value_216 = local_t2p_l4_683efe3e44_19
            if value_216 is None:
                raise PortableFault(1, None)
            value_217 = value_216._value if not value_216._state else value_216.get()
            value_218 = (value_217._fields[4].get() if value_217._addressed & (1 << 4) else value_217._fields[4])
            if value_218 is None:
                raise PortableFault(1, None)
            value_219 = value_218._value if not value_218._state else value_218.get()
            value_220 = (value_219._fields[3].get() if value_219._addressed & (1 << 3) else value_219._fields[3])
            return value_220
        else:
            pass
        value_221 = local_t2p_l3_4724bf89c3_0
        value_222 = value_221 == "fileURLToPath"
        if value_222:
            value_223 = local_t2p_l4_683efe3e44_19
            if value_223 is None:
                raise PortableFault(1, None)
            value_224 = value_223._value if not value_223._state else value_223.get()
            value_225 = (value_224._fields[4].get() if value_224._addressed & (1 << 4) else value_224._fields[4])
            if value_225 is None:
                raise PortableFault(1, None)
            value_226 = value_225._value if not value_225._state else value_225.get()
            value_227 = (value_226._fields[4].get() if value_226._addressed & (1 << 4) else value_226._fields[4])
            return value_227
        else:
            pass
        value_228 = local_t2p_l3_4724bf89c3_0
        value_229 = "t2p: main native binding is not admitted: " + value_228
        value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_229, True)
        return value_230
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09 = False
def fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
    global _linked_fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09 = True
    try:
        value_3 = local_t2p_l5_b0cb50bf84_0
        value_4 = value_3.tag
        value_5 = value_4 == 4
        if value_5:
            value_6 = local_t2p_l5_b0cb50bf84_0
            if value_6.tag != 4:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            return value_7
        else:
            pass
        value_8 = local_t2p_l6_67104717c4_1
        value_9 = "t2p: native main " + value_8
        value_10 = value_9 + " requires its original string protocol"
        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10, True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17 = False
def fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
        local_t2p_l9_48b1474cb7_2 = local_t2p_l9_48b1474cb7_2._value if not local_t2p_l9_48b1474cb7_2._state else local_t2p_l9_48b1474cb7_2.get()
    global _linked_fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17, unit_4d89f1d7a209, unit_583df7cec974, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c790a5ee1f15, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17 = True
    try:
        value_4 = local_t2p_l7_cf2c831fd4_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[23].get() if value_5._addressed & (1 << 23) else value_5._fields[23])
        value_7 = not (value_6)
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron main owner is retired", True)
            return value_8
        else:
            pass
        value_9 = local_t2p_l7_cf2c831fd4_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[22].get() if value_10._addressed & (1 << 22) else value_10._fields[22])
        value_12 = value_11.tag
        value_13 = value_12 == 1
        if value_13:
            value_14 = local_t2p_l7_cf2c831fd4_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[22].get() if value_15._addressed & (1 << 22) else value_15._fields[22])
            if value_16.tag != 1:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21.invoke()
            local_t2p_l10_bfb1783f2d_22 = value_22
            value_24 = local_t2p_l7_cf2c831fd4_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[23].get() if value_25._addressed & (1 << 23) else value_25._fields[23])
            value_27 = not (value_26)
            if value_27:
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron main owner retired during its readiness check", True)
                return value_28
            else:
                pass
            value_29 = local_t2p_l10_bfb1783f2d_22
            value_30 = not (value_29)
            if value_30:
                value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_31, "Cannot create BrowserWindow before app is ready", True)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_32, True)
                return value_33
            else:
                pass
        else:
            pass
        value_34 = local_t2p_l7_cf2c831fd4_0
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[7].get() if value_35._addressed & (1 << 7) else value_35._fields[7])
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
        value_39 = local_t2p_l8_73d7c64049_1
        if value_38 is None:
            raise PortableFault(1, None)
        value_40 = value_38.invoke(value_39)
        local_t2p_l11_3de17e38ad_40 = value_40
        value_42 = local_t2p_l7_cf2c831fd4_0
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = (value_43._fields[23].get() if value_43._addressed & (1 << 23) else value_43._fields[23])
        value_45 = not (value_44)
        if value_45:
            value_46 = local_t2p_l7_cf2c831fd4_0
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[7].get() if value_47._addressed & (1 << 7) else value_47._fields[7])
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[6].get() if value_49._addressed & (1 << 6) else value_49._fields[6])
            value_51 = local_t2p_l11_3de17e38ad_40
            if value_50 is None:
                raise PortableFault(1, None)
            value_52 = value_50.invoke(value_51)
            value_53 = not (value_52)
            if value_53:
                value_54 = local_t2p_l7_cf2c831fd4_0
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = (value_55._fields[7].get() if value_55._addressed & (1 << 7) else value_55._fields[7])
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56._value if not value_56._state else value_56.get()
                value_58 = (value_57._fields[5].get() if value_57._addressed & (1 << 5) else value_57._fields[5])
                value_59 = local_t2p_l11_3de17e38ad_40
                if value_58 is None:
                    raise PortableFault(1, None)
                value_60 = value_58.invoke(value_59)
            else:
                pass
            value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron main retired during window creation", True)
            return value_61
        else:
            pass
        value_62 = local_t2p_l7_cf2c831fd4_0
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = (value_63._fields[22].get() if value_63._addressed & (1 << 22) else value_63._fields[22])
        value_65 = local_t2p_l9_48b1474cb7_2
        value_66 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_24bb544553(state, value_64, value_65, True)
        local_t2p_l12_ce5cecb714_66 = value_66
        value_68 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_68 = value_68._value if not value_68._state else value_68.get()
        value_69 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_68, True)
        value_70 = [_Cell(item) for item in ("mainFrame", "setWindowOpenHandler", "on", "send",)]
        value_71 = _Vector(value_70, 4)
        local_t2p_l13_7c5e0b83ce_71 = _Cell(value_71)
        value_73 = local_t2p_l13_7c5e0b83ce_71
        value_74 = value_73
        value_75 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_69, "WebContents", value_74, False, True)
        local_t2p_l14_1e0578a88a_75 = value_75
        value_77 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_77 = value_77._value if not value_77._state else value_77.get()
        value_78 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_77, True)
        value_79 = _Vector([], 0)
        local_t2p_l15_c11a0aeb31_79 = _Cell(value_79)
        value_81 = local_t2p_l15_c11a0aeb31_79
        value_82 = value_81
        value_83 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_78, "WebFrameMain", value_82, False, True)
        local_t2p_l16_0ee134e0ea_83 = value_83
        value_85 = local_t2p_l12_ce5cecb714_66
        value_86 = local_t2p_l11_3de17e38ad_40
        value_87 = local_t2p_l14_1e0578a88a_75
        value_88 = local_t2p_l16_0ee134e0ea_83
        value_89 = _Vector([], 0)
        local_t2p_l17_abcbcd630c_89 = _Cell(value_89)
        value_91 = local_t2p_l17_abcbcd630c_89
        value_92 = value_91
        value_93 = _Vector([], 0)
        local_t2p_l18_8601e4b9fd_93 = _Cell(value_93)
        value_95 = local_t2p_l18_8601e4b9fd_93
        value_96 = value_95
        value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_98 = _Vector([], 0)
        local_t2p_l19_4c1a73dcb3_98 = _Cell(value_98)
        value_100 = local_t2p_l19_4c1a73dcb3_98
        value_101 = value_100
        value_102 = Type_t2p_rt_electron_main_ts_JsMainWindow_302_7ca6150840(value_85, value_86, value_87, value_88, False, value_92, value_96, value_97, value_101)
        local_t2p_l20_414de710bd_102 = _Cell(value_102)
        value_104 = local_t2p_l20_414de710bd_102
        value_105 = value_104
        local_t2p_l21_5df930dc86_105 = value_105
        value_107 = local_t2p_l7_cf2c831fd4_0
        if value_107 is None:
            raise PortableFault(1, None)
        value_108 = value_107._value if not value_107._state else value_107.get()
        value_109 = (value_108._fields[8].get() if value_108._addressed & (1 << 8) else value_108._fields[8])
        if value_109 is None:
            raise PortableFault(1, None)
        value_110 = value_109._value if not value_109._state else value_109.get()
        value_111 = local_t2p_l21_5df930dc86_105
        value_112 = value_110.capacity
        try:
            value_110.cells.append(_Cell(value_111))
            value_113 = len(value_110.cells)
            value_110.capacity = value_112 if value_113 <= value_112 else max(value_113, max(1, value_112 * 2))
            if value_110.capacity != value_112:
                value_110.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_114 = local_t2p_l12_ce5cecb714_66
        value_115 = local_t2p_l14_1e0578a88a_75
        value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_114, "webContents", value_115, True)
        value_117 = local_t2p_l14_1e0578a88a_75
        value_118 = local_t2p_l16_0ee134e0ea_83
        value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_117, "mainFrame", value_118, True)
        value_120 = local_t2p_l7_cf2c831fd4_0
        if value_120 is None:
            raise PortableFault(1, None)
        value_121 = value_120._value if not value_120._state else value_120.get()
        value_122 = (value_121._fields[22].get() if value_121._addressed & (1 << 22) else value_121._fields[22])
        value_123 = local_t2p_l12_ce5cecb714_66
        value_124 = local_t2p_l11_3de17e38ad_40
        value_125 = local_t2p_l7_cf2c831fd4_0
        value_126 = _Cell(value_125)
        value_127 = local_t2p_l11_3de17e38ad_40
        value_128 = _Cell(value_127)
        value_129 = local_t2p_l21_5df930dc86_105
        value_130 = _Cell(value_129)
        def value_131(capture0, capture1, capture2):
            def invoke():
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8(state, capture0, capture1, capture2)
            def clone():
                value_132 = capture0._value if not capture0._state else capture0.get()
                value_133 = _Cell(value_132)
                value_134 = capture1._value if not capture1._state else capture1.get()
                value_135 = _storage._copy_e18b50ad06c684(value_134, True)
                value_136 = _Cell(value_135)
                value_137 = capture2._value if not capture2._state else capture2.get()
                value_138 = _Cell(value_137)
                return value_131(value_133, value_136, value_138)
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8), (state, capture0, capture1, capture2,))
        value_139 = value_131(value_126, value_128, value_130)
        value_140 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_17bb124003(state, value_122, value_123, value_124, value_139, True)
        value_141 = local_t2p_l7_cf2c831fd4_0
        if value_141 is None:
            raise PortableFault(1, None)
        value_142 = value_141._value if not value_141._state else value_141.get()
        value_143 = (value_142._fields[22].get() if value_142._addressed & (1 << 22) else value_142._fields[22])
        value_144 = value_143.tag
        value_145 = value_144 == 0
        if value_145:
            value_146 = local_t2p_l12_ce5cecb714_66
            value_147 = local_t2p_l12_ce5cecb714_66
            value_148 = _Cell(value_147)
            value_149 = local_t2p_l21_5df930dc86_105
            value_150 = _Cell(value_149)
            def value_151(capture0, capture1):
                def invoke(argument2, argument3):
                    return fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                def clone():
                    value_152 = capture0._value if not capture0._state else capture0.get()
                    value_153 = _storage._copy_e18b50ad06c684(value_152, True)
                    value_154 = _Cell(value_153)
                    value_155 = capture1._value if not capture1._state else capture1.get()
                    value_156 = _Cell(value_155)
                    return value_151(value_154, value_156)
                return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27), (state, capture0, capture1,))
            value_157 = value_151(value_148, value_150)
            value_158 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, "once", value_157, True)
            value_159 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_146, "once", value_158, True)
        else:
            pass
        value_160 = local_t2p_l12_ce5cecb714_66
        value_161 = local_t2p_l7_cf2c831fd4_0
        value_162 = _Cell(value_161)
        value_163 = local_t2p_l11_3de17e38ad_40
        value_164 = _Cell(value_163)
        value_165 = local_t2p_l12_ce5cecb714_66
        value_166 = _Cell(value_165)
        def value_167(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_168 = capture0._value if not capture0._state else capture0.get()
                value_169 = _Cell(value_168)
                value_170 = capture1._value if not capture1._state else capture1.get()
                value_171 = _storage._copy_e18b50ad06c684(value_170, True)
                value_172 = _Cell(value_171)
                value_173 = capture2._value if not capture2._state else capture2.get()
                value_174 = _storage._copy_e18b50ad06c684(value_173, True)
                value_175 = _Cell(value_174)
                return value_167(value_169, value_172, value_175)
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17), (state, capture0, capture1, capture2,))
        value_176 = value_167(value_162, value_164, value_166)
        value_177 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, "loadFile", value_176, True)
        value_178 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_160, "loadFile", value_177, True)
        value_179 = local_t2p_l12_ce5cecb714_66
        value_180 = local_t2p_l7_cf2c831fd4_0
        value_181 = _Cell(value_180)
        value_182 = local_t2p_l11_3de17e38ad_40
        value_183 = _Cell(value_182)
        def value_184(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_185 = capture0._value if not capture0._state else capture0.get()
                value_186 = _Cell(value_185)
                value_187 = capture1._value if not capture1._state else capture1.get()
                value_188 = _storage._copy_e18b50ad06c684(value_187, True)
                value_189 = _Cell(value_188)
                return value_184(value_186, value_189)
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5), (state, capture0, capture1,))
        value_190 = value_184(value_181, value_183)
        value_191 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, "show", value_190, True)
        value_192 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_179, "show", value_191, True)
        value_193 = local_t2p_l12_ce5cecb714_66
        value_194 = local_t2p_l7_cf2c831fd4_0
        value_195 = _Cell(value_194)
        value_196 = local_t2p_l11_3de17e38ad_40
        value_197 = _Cell(value_196)
        def value_198(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_199 = capture0._value if not capture0._state else capture0.get()
                value_200 = _Cell(value_199)
                value_201 = capture1._value if not capture1._state else capture1.get()
                value_202 = _storage._copy_e18b50ad06c684(value_201, True)
                value_203 = _Cell(value_202)
                return value_198(value_200, value_203)
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5), (state, capture0, capture1,))
        value_204 = value_198(value_195, value_197)
        value_205 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, "destroy", value_204, True)
        value_206 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_193, "destroy", value_205, True)
        value_207 = local_t2p_l7_cf2c831fd4_0
        if value_207 is None:
            raise PortableFault(1, None)
        value_208 = value_207._value if not value_207._state else value_207.get()
        value_209 = (value_208._fields[22].get() if value_208._addressed & (1 << 22) else value_208._fields[22])
        value_210 = value_209.tag
        value_211 = value_210 == 0
        if value_211:
            value_212 = local_t2p_l12_ce5cecb714_66
            value_213 = local_t2p_l7_cf2c831fd4_0
            value_214 = _Cell(value_213)
            value_215 = local_t2p_l11_3de17e38ad_40
            value_216 = _Cell(value_215)
            value_217 = local_t2p_l21_5df930dc86_105
            value_218 = _Cell(value_217)
            def value_219(capture0, capture1, capture2):
                def invoke(argument3, argument4):
                    return fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                def clone():
                    value_220 = capture0._value if not capture0._state else capture0.get()
                    value_221 = _Cell(value_220)
                    value_222 = capture1._value if not capture1._state else capture1.get()
                    value_223 = _storage._copy_e18b50ad06c684(value_222, True)
                    value_224 = _Cell(value_223)
                    value_225 = capture2._value if not capture2._state else capture2.get()
                    value_226 = _Cell(value_225)
                    return value_219(value_221, value_224, value_226)
                return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777), (state, capture0, capture1, capture2,))
            value_227 = value_219(value_214, value_216, value_218)
            value_228 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, "isDestroyed", value_227, True)
            value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_212, "isDestroyed", value_228, True)
        else:
            pass
        value_230 = local_t2p_l14_1e0578a88a_75
        value_231 = local_t2p_l21_5df930dc86_105
        value_232 = _Cell(value_231)
        def value_233(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_234 = capture0._value if not capture0._state else capture0.get()
                value_235 = _Cell(value_234)
                return value_233(value_235)
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e), (state, capture0,))
        value_236 = value_233(value_232)
        value_237 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, "setWindowOpenHandler", value_236, True)
        value_238 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_230, "setWindowOpenHandler", value_237, True)
        value_239 = local_t2p_l14_1e0578a88a_75
        value_240 = local_t2p_l14_1e0578a88a_75
        value_241 = _Cell(value_240)
        value_242 = local_t2p_l21_5df930dc86_105
        value_243 = _Cell(value_242)
        def value_244(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_245 = capture0._value if not capture0._state else capture0.get()
                value_246 = _storage._copy_e18b50ad06c684(value_245, True)
                value_247 = _Cell(value_246)
                value_248 = capture1._value if not capture1._state else capture1.get()
                value_249 = _Cell(value_248)
                return value_244(value_247, value_249)
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa), (state, capture0, capture1,))
        value_250 = value_244(value_241, value_243)
        value_251 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, "on", value_250, True)
        value_252 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_239, "on", value_251, True)
        value_253 = local_t2p_l12_ce5cecb714_66
        return value_253
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444 = False
def fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444(state, local_t2p_l22_ac72df1520_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444, unit_583df7cec974, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444 = True
    try:
        value_2 = local_t2p_l22_ac72df1520_0
        value_3 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_4 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_5 = unit_583df7cec974.Type_t2p_rt_electron_window_transitions_ts_Js_246302e526._empty_0
        value_6 = fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8(state, value_2, value_3, value_4, value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c = False
def fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
        local_t2p_l25_e68f9c066f_2 = local_t2p_l25_e68f9c066f_2._value if not local_t2p_l25_e68f9c066f_2._state else local_t2p_l25_e68f9c066f_2.get()
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c, unit_583df7cec974, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c = True
    try:
        value_4 = local_t2p_l24_80c640f929_1
        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_4, True)
        value_6 = not (value_5)
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l25_e68f9c066f_2
            value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_8, True)
            value_10 = not (value_9)
            value_7 = value_10
        if value_7:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron main timers require a callable scheduler and cancellation pair", True)
        else:
            pass
        value_12 = local_t2p_l23_70c7383ef8_0
        value_13 = local_t2p_l24_80c640f929_1
        value_14 = local_t2p_l25_e68f9c066f_2
        value_15 = unit_583df7cec974.Type_t2p_rt_electron_window_transitions_ts_Js_246302e526._empty_0
        value_16 = fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8(state, value_12, value_13, value_14, value_15, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b = False
def fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, local_t2p_l28_fa5f01525c_2, local_t2p_l29_4c5d1997b2_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
        local_t2p_l27_bbe1d21ecf_1 = local_t2p_l27_bbe1d21ecf_1._value if not local_t2p_l27_bbe1d21ecf_1._state else local_t2p_l27_bbe1d21ecf_1.get()
        local_t2p_l28_fa5f01525c_2 = local_t2p_l28_fa5f01525c_2._value if not local_t2p_l28_fa5f01525c_2._state else local_t2p_l28_fa5f01525c_2.get()
        local_t2p_l29_4c5d1997b2_3 = local_t2p_l29_4c5d1997b2_3._value if not local_t2p_l29_4c5d1997b2_3._state else local_t2p_l29_4c5d1997b2_3.get()
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b, unit_583df7cec974, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b = True
    try:
        value_5 = local_t2p_l26_3953cfda15_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        value_8 = value_7 != "darwin"
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: window transition methods require the selected Darwin profile", True)
        else:
            pass
        value_10 = local_t2p_l27_bbe1d21ecf_1
        value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l28_fa5f01525c_2
            value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_14, True)
            value_16 = not (value_15)
            value_13 = value_16
        if value_13:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron window timers require callable schedule and cancel", True)
        else:
            pass
        value_18 = local_t2p_l26_3953cfda15_0
        value_19 = local_t2p_l27_bbe1d21ecf_1
        value_20 = local_t2p_l28_fa5f01525c_2
        value_21 = local_t2p_l29_4c5d1997b2_3
        value_22 = value_21
        value_23 = unit_583df7cec974.Type_t2p_rt_electron_window_transitions_ts_Js_246302e526(1, (value_22,))
        value_24 = fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8(state, value_18, value_19, value_20, value_23, True)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2 = False
def fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2(state, local_t2p_l30_f4b3324412_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
    global _linked_fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2, unit_2c6c4e2fd794, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2:
        from pcc_electron.runtime.units.runtime_source import electron_main_process_14eaa25968 as unit_2c6c4e2fd794
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2 = True
    try:
        value_2 = local_t2p_l30_f4b3324412_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        value_5 = value_4 == "darwin"
        value_6 = value_5
        if value_5:
            value_7 = unit_2c6c4e2fd794.fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a(state)
            value_6 = value_7
        if value_6:
            value_8 = unit_2c6c4e2fd794.fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90(state)
            return value_8
        else:
            pass
        value_9 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9, True)
        value_11 = _Cell("platform")
        value_12 = _Vector([value_11], 1)
        local_t2p_l31_c45a39a612_12 = _Cell(value_12)
        value_14 = local_t2p_l31_c45a39a612_12
        value_15 = value_14
        value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_10, "Electron main process", value_15, False, True)
        local_t2p_l32_adacdc6612_16 = value_16
        value_18 = local_t2p_l32_adacdc6612_16
        value_19 = local_t2p_l30_f4b3324412_0
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_21, True)
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "platform", value_22, True)
        value_24 = local_t2p_l32_adacdc6612_16
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8 = False
def fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
        local_t2p_l35_b2aa569bbd_2 = local_t2p_l35_b2aa569bbd_2._value if not local_t2p_l35_b2aa569bbd_2._state else local_t2p_l35_b2aa569bbd_2.get()
        local_t2p_l36_817f2a98e4_3 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
    global _linked_fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8, unit_0b3ca18efdac, unit_3d3b7cf4586c, unit_3eb77e304436, unit_4af26af0e95d, unit_583df7cec974, unit_59bd8e19b0fc, unit_59e5b5f655e4, unit_6cd19567df97, unit_6ec0dbd18efc, unit_7687066f878b, unit_76da72ea933b, unit_7b3fe7ddb961, unit_7b538c3c2577, unit_8214ab73f18b, unit_8a4da01f0481, unit_978244ecfe9e, unit_99ce90b43d1a, unit_a2eb108baab0, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ade2c7ca0b21, unit_c2ac3f5fb2c9, unit_c790a5ee1f15, unit_cda52676dcd1, unit_d31aac0c3202, unit_de618a50001c, unit_f0718a1c1525, unit_f27a6b9cd6f7, unit_f352d4d30781, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8:
        from pcc_electron.runtime.units.runtime_source import electron_theme_376882be75 as unit_0b3ca18efdac
        from pcc_electron.runtime.units.runtime_source import electron_session_f1f64b73b0 as unit_3d3b7cf4586c
        from pcc_electron.runtime.units.runtime_source import electron_media_preferences_411700423f as unit_3eb77e304436
        from pcc_electron.runtime.units.runtime_source import electron_shell_835778eeb0 as unit_4af26af0e95d
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        from pcc_node_runtime.runtime.units.runtime_source import node_fetch_24d56abf56 as unit_59e5b5f655e4
        from pcc_electron.runtime.units.runtime_source import electron_power_d50c9e9ebc as unit_6cd19567df97
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source import standard_globals_36d2477e07 as unit_7687066f878b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_electron.runtime.units.runtime_source import electron_dialog_7b1d0d10e9 as unit_7b538c3c2577
        from pcc_electron.runtime.units.runtime_source import electron_event_1eb9ab9214 as unit_8214ab73f18b
        from pcc_electron.runtime.units.runtime_source import electron_native_image_f7016707c9 as unit_8a4da01f0481
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import electron_clipboard_08d40eb3ec as unit_99ce90b43d1a
        from pcc_electron.runtime.units.runtime_source import electron_tray_e81b3e9854 as unit_a2eb108baab0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source import electron_main_paths_8d0ca94ca6 as unit_ade2c7ca0b21
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        from pcc_node_runtime.runtime.units.runtime_source import node_web_crypto_59afb58d5e as unit_cda52676dcd1
        from pcc_electron.runtime.units.runtime_source import electron_protocol_3bee5fda53 as unit_d31aac0c3202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_node_runtime.runtime.units.runtime_source import electron_node_uuid_c5f313b1c0 as unit_f0718a1c1525
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_electron.runtime.units.runtime_source import electron_main_metadata_5cbf3b28a1 as unit_f352d4d30781
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8 = True
    try:
        value_5 = local_t2p_l33_2273933e52_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        value_8 = value_7 != "darwin"
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l33_2273933e52_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
            value_13 = value_12 != "linux"
            value_9 = value_13
        if value_9:
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: this main path/URL host profile needs independent admission", True)
        else:
            pass
        value_15 = [_Cell(item) for item in ("Object", "Reflect", "Date", "Array", "String", "Number", "Boolean", "JSON", "Promise", "Error", "AggregateError", "TypeError", "RangeError", "ReferenceError", "SyntaxError", "Symbol", "Map", "Set", "WeakMap", "WeakSet", "parseInt", "parseFloat", "isNaN", "isFinite", "undefined", "NaN", "Infinity", "URL", "process", "globalThis",)]
        value_16 = _Vector(value_15, 30)
        local_t2p_l37_91a9f6584d_16 = _Cell(value_16)
        value_18 = local_t2p_l37_91a9f6584d_16
        value_19 = value_18
        local_t2p_l38_1ba6fabe56_19 = value_19
        value_21 = [_Cell(item) for item in ("decodeURIComponent", "URIError", "Response", "Uint8Array",)]
        value_22 = _Vector(value_21, 4)
        local_t2p_l39_f5e4bdac94_22 = _Cell(value_22)
        value_24 = local_t2p_l39_f5e4bdac94_22
        value_25 = value_24
        local_t2p_l40_8779ef86a9_25 = value_25
        value_27 = local_t2p_l38_1ba6fabe56_19
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = len(value_28.cells)
        value_30 = int(value_29) & ((1 << 64) - 1)
        value_31 = float(value_30)
        local_t2p_l41_2e65edf862_31 = value_31
        local_t2p_l42_cf6373f4d7_32 = 0.0
        while True:
            value_34 = local_t2p_l42_cf6373f4d7_32
            value_35 = local_t2p_l40_8779ef86a9_25
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = len(value_36.cells)
            value_38 = int(value_37) & ((1 << 64) - 1)
            value_39 = float(value_38)
            value_40 = value_34 < value_39
            value_41 = value_40
            if not value_41:
                break
            try:
                value_42 = local_t2p_l38_1ba6fabe56_19
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = local_t2p_l40_8779ef86a9_25
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = local_t2p_l42_cf6373f4d7_32
                value_47 = value_46
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 64) - 1)
                if value_48 < 0 or value_48 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_49 = value_45.cells[value_48]
                value_49 = value_49._value if not value_49._state else value_49.get()
                value_50 = value_43.capacity
                try:
                    value_43.cells.append(_Cell(value_49))
                    value_51 = len(value_43.cells)
                    value_43.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                    if value_43.capacity != value_50:
                        value_43.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_52 = local_t2p_l42_cf6373f4d7_32
                value_53 = value_52 + 1.0
                local_t2p_l42_cf6373f4d7_32 = value_53
            except _Continue:
                continue
            except _Break:
                break
        value_54 = local_t2p_l34_ff37ecc8ca_1
        value_55 = value_54.tag
        value_56 = value_55 != 0
        if value_56:
            value_57 = local_t2p_l38_1ba6fabe56_19
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = value_58.capacity
            try:
                value_58.cells.append(_Cell("setTimeout"))
                value_60 = len(value_58.cells)
                value_58.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                if value_58.capacity != value_59:
                    value_58.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_61 = local_t2p_l38_1ba6fabe56_19
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = value_62.capacity
            try:
                value_62.cells.append(_Cell("clearTimeout"))
                value_64 = len(value_62.cells)
                value_62.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                if value_62.capacity != value_63:
                    value_62.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_65 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_65 = value_65._value if not value_65._state else value_65.get()
        value_66 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_65, True)
        value_67 = local_t2p_l38_1ba6fabe56_19
        value_68 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_66, "Electron main global", value_67, False, True)
        local_t2p_l43_afdf41e8b9_68 = value_68
        value_70 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_70 = value_70._value if not value_70._state else value_70.get()
        value_71 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_70, True)
        value_72 = _Cell("getAppPath")
        value_73 = _Vector([value_72], 1)
        local_t2p_l44_98e87f3811_73 = _Cell(value_73)
        value_75 = local_t2p_l44_98e87f3811_73
        value_76 = value_75
        value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_71, "Electron app", value_76, False, True)
        local_t2p_l45_43479e4ff3_77 = value_77
        value_79 = local_t2p_l33_2273933e52_0
        value_80 = fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2(state, value_79, True)
        local_t2p_l46_1d7e83e9bb_80 = value_80
        def value_82():
            def invoke(argument0):
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_12_f0b2815a60(state, _Cell(argument0))
            def clone():
                return value_82()
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_12_f0b2815a60, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_12_f0b2815a60), (state, ))
        value_83 = value_82()
        value_84 = unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_83)
        local_t2p_l47_e24738c294_84 = _Cell(value_84)
        value_86 = local_t2p_l47_e24738c294_84
        value_87 = value_86
        local_t2p_l48_6e13c3f6c3_87 = value_87
        value_89 = unit_ade2c7ca0b21.fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a(state)
        local_t2p_l49_dfa465f779_89 = value_89
        value_91 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf(state)
        local_t2p_l50_a93244f920_91 = value_91
        value_93 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2(state)
        local_t2p_l51_495981ac44_93 = value_93
        value_95 = local_t2p_l43_afdf41e8b9_68
        value_96 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87(state, value_95, True)
        local_t2p_l52_4223434bf1_96 = value_96
        value_98 = local_t2p_l50_a93244f920_91
        if value_98 is None:
            raise PortableFault(1, None)
        value_99 = value_98._value if not value_98._state else value_98.get()
        value_100 = (value_99._fields[1].get() if value_99._addressed & (1 << 1) else value_99._fields[1])
        value_101 = unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675(state, value_100, True)
        local_t2p_l53_5fc9cb59f5_101 = value_101
        value_103 = local_t2p_l48_6e13c3f6c3_87
        value_104 = local_t2p_l43_afdf41e8b9_68
        value_105 = unit_d31aac0c3202.fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b(state, value_103, value_104, True)
        local_t2p_l54_0591951947_105 = value_105
        value_107 = local_t2p_l48_6e13c3f6c3_87
        value_108 = local_t2p_l54_0591951947_105
        value_109 = local_t2p_l50_a93244f920_91
        if value_109 is None:
            raise PortableFault(1, None)
        value_110 = value_109._value if not value_109._state else value_109.get()
        value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
        value_112 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_112 = value_112._value if not value_112._state else value_112.get()
        value_113 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_112, True)
        value_114 = unit_3d3b7cf4586c.fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731(state, value_107, value_108, value_111, value_113, True)
        local_t2p_l55_88de113ff7_114 = value_114
        value_116 = local_t2p_l36_817f2a98e4_3
        value_117 = local_t2p_l48_6e13c3f6c3_87
        value_118 = local_t2p_l50_a93244f920_91
        if value_118 is None:
            raise PortableFault(1, None)
        value_119 = value_118._value if not value_118._state else value_118.get()
        value_120 = (value_119._fields[0].get() if value_119._addressed & (1 << 0) else value_119._fields[0])
        value_121 = local_t2p_l51_495981ac44_93
        value_122 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_a09be47576(state, value_116, value_117, value_120, value_121, True)
        local_t2p_l56_3eec12e389_122 = value_122
        value_124 = local_t2p_l43_afdf41e8b9_68
        value_125 = local_t2p_l45_43479e4ff3_77
        value_126 = local_t2p_l56_3eec12e389_122
        value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_128 = local_t2p_l46_1d7e83e9bb_80
        value_129 = local_t2p_l49_dfa465f779_89
        value_130 = local_t2p_l48_6e13c3f6c3_87
        value_131 = local_t2p_l48_6e13c3f6c3_87
        value_132 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c(state, value_131, True)
        value_133 = local_t2p_l33_2273933e52_0
        value_134 = _Vector([], 0)
        local_t2p_l57_b6d032597d_134 = _Cell(value_134)
        value_136 = local_t2p_l57_b6d032597d_134
        value_137 = value_136
        value_138 = unit_99ce90b43d1a.fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b(state)
        value_139 = unit_7b538c3c2577.fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc(state)
        value_140 = local_t2p_l54_0591951947_105
        value_141 = local_t2p_l55_88de113ff7_114
        value_142 = local_t2p_l50_a93244f920_91
        if value_142 is None:
            raise PortableFault(1, None)
        value_143 = value_142._value if not value_142._state else value_142.get()
        value_144 = (value_143._fields[1].get() if value_143._addressed & (1 << 1) else value_143._fields[1])
        value_145 = unit_3eb77e304436.fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2(state, value_144, True)
        value_146 = unit_4af26af0e95d.fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff(state)
        value_147 = unit_f0718a1c1525.fn_t2p_rt_electron_node_uuid_ts_jsElectronN_41b35d76d1(state)
        value_148 = local_t2p_l53_5fc9cb59f5_101
        value_149 = local_t2p_l48_6e13c3f6c3_87
        value_150 = local_t2p_l50_a93244f920_91
        if value_150 is None:
            raise PortableFault(1, None)
        value_151 = value_150._value if not value_150._state else value_150.get()
        value_152 = (value_151._fields[0].get() if value_151._addressed & (1 << 0) else value_151._fields[0])
        value_153 = unit_6cd19567df97.fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc(state, value_149, value_152, True)
        value_154 = local_t2p_l52_4223434bf1_96
        value_155 = local_t2p_l52_4223434bf1_96
        value_156 = local_t2p_l53_5fc9cb59f5_101
        value_157 = local_t2p_l50_a93244f920_91
        if value_157 is None:
            raise PortableFault(1, None)
        value_158 = value_157._value if not value_157._state else value_157.get()
        value_159 = (value_158._fields[1].get() if value_158._addressed & (1 << 1) else value_158._fields[1])
        value_160 = local_t2p_l48_6e13c3f6c3_87
        value_161 = unit_a2eb108baab0.fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c(state, value_155, value_156, value_159, value_160, True)
        value_162 = local_t2p_l51_495981ac44_93
        value_163 = local_t2p_l50_a93244f920_91
        if value_163 is None:
            raise PortableFault(1, None)
        value_164 = value_163._value if not value_163._state else value_163.get()
        value_165 = (value_164._fields[1].get() if value_164._addressed & (1 << 1) else value_164._fields[1])
        value_166 = local_t2p_l51_495981ac44_93
        value_167 = local_t2p_l48_6e13c3f6c3_87
        value_168 = local_t2p_l43_afdf41e8b9_68
        value_169 = unit_0b3ca18efdac.fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c(state, value_165, value_166, value_167, value_168, True)
        value_170 = Type_t2p_rt_electron_main_ts_JsElectronMain_3_376399bd52(value_124, value_125, value_127, value_128, value_129, value_130, value_132, value_133, value_137, value_138, value_139, value_140, value_141, value_145, value_146, value_147, value_148, value_153, value_154, value_161, value_169, value_162, value_126, True)
        local_t2p_l58_6c79e4146d_170 = _Cell(value_170)
        value_172 = local_t2p_l58_6c79e4146d_170
        value_173 = value_172
        local_t2p_l59_1390630493_173 = value_173
        value_175 = None
        try:
            value_177 = local_t2p_l48_6e13c3f6c3_87
            if value_177 is None:
                raise PortableFault(1, None)
            value_178 = value_177._value if not value_177._state else value_177.get()
            value_176 = value_178
        except PortableFault as value_179:
            value_175 = value_179
            value_176 = None
        value_180 = local_t2p_l59_1390630493_173
        value_181 = _Cell(value_180)
        def value_182(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620(state, capture0, _Cell(argument1))
            def clone():
                value_183 = capture0._value if not capture0._state else capture0.get()
                value_184 = _Cell(value_183)
                return value_182(value_184)
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620), (state, capture0,))
        value_185 = value_182(value_181)
        if value_175 is not None:
            raise value_175
        value_176._cell(0).value = value_185
        local_t2p_l60_9f8a8b22eb_185 = 0.0
        while True:
            value_187 = local_t2p_l60_9f8a8b22eb_185
            value_188 = local_t2p_l41_2e65edf862_31
            value_189 = value_187 < value_188
            value_190 = value_189
            if not value_190:
                break
            try:
                value_191 = local_t2p_l43_afdf41e8b9_68
                value_192 = local_t2p_l38_1ba6fabe56_19
                if value_192 is None:
                    raise PortableFault(1, None)
                value_193 = value_192._value if not value_192._state else value_192.get()
                value_194 = local_t2p_l60_9f8a8b22eb_185
                value_195 = value_194
                if math.isnan(value_195):
                    value_195 = 0
                elif math.isinf(value_195):
                    value_195 = ((1 << 64) - 1) if value_195 > 0 else 0
                else:
                    value_195 = int(value_195)
                value_196 = int(value_195) & ((1 << 64) - 1)
                if value_196 < 0 or value_196 >= len(value_193.cells):
                    raise PortableFault(1, None)
                value_197 = value_193.cells[value_196]
                value_197 = value_197._value if not value_197._state else value_197.get()
                value_198 = local_t2p_l38_1ba6fabe56_19
                if value_198 is None:
                    raise PortableFault(1, None)
                value_199 = value_198._value if not value_198._state else value_198.get()
                value_200 = local_t2p_l60_9f8a8b22eb_185
                value_201 = value_200
                if math.isnan(value_201):
                    value_201 = 0
                elif math.isinf(value_201):
                    value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                else:
                    value_201 = int(value_201)
                value_202 = int(value_201) & ((1 << 64) - 1)
                if value_202 < 0 or value_202 >= len(value_199.cells):
                    raise PortableFault(1, None)
                value_203 = value_199.cells[value_202]
                value_203 = value_203._value if not value_203._state else value_203.get()
                value_204 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, value_203, True)
                value_205 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_191, value_197, value_204, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_206 = local_t2p_l60_9f8a8b22eb_185
                value_207 = value_206 + 1.0
                local_t2p_l60_9f8a8b22eb_185 = value_207
            except _Continue:
                continue
            except _Break:
                break
        value_208 = local_t2p_l43_afdf41e8b9_68
        value_209 = value_208.tag
        value_210 = value_209 == 7
        if value_210:
            local_t2p_l61_2f58a2b6a6_210 = 0.0
            while True:
                value_212 = local_t2p_l61_2f58a2b6a6_210
                value_213 = local_t2p_l40_8779ef86a9_25
                if value_213 is None:
                    raise PortableFault(1, None)
                value_214 = value_213._value if not value_213._state else value_213.get()
                value_215 = len(value_214.cells)
                value_216 = int(value_215) & ((1 << 64) - 1)
                value_217 = float(value_216)
                value_218 = value_212 < value_217
                value_219 = value_218
                if not value_219:
                    break
                try:
                    value_220 = local_t2p_l40_8779ef86a9_25
                    if value_220 is None:
                        raise PortableFault(1, None)
                    value_221 = value_220._value if not value_220._state else value_220.get()
                    value_222 = local_t2p_l61_2f58a2b6a6_210
                    value_223 = value_222
                    if math.isnan(value_223):
                        value_223 = 0
                    elif math.isinf(value_223):
                        value_223 = ((1 << 64) - 1) if value_223 > 0 else 0
                    else:
                        value_223 = int(value_223)
                    value_224 = int(value_223) & ((1 << 64) - 1)
                    if value_224 < 0 or value_224 >= len(value_221.cells):
                        raise PortableFault(1, None)
                    value_225 = value_221.cells[value_224]
                    value_225 = value_225._value if not value_225._state else value_225.get()
                    local_t2p_l62_b3013a9588_225 = value_225
                    value_227 = local_t2p_l62_b3013a9588_225
                    value_228 = value_227 == "Response"
                    if value_228:
                        value_230 = local_t2p_l62_b3013a9588_225
                        value_231 = unit_59e5b5f655e4.fn_t2p_rt_node_fetch_ts_jsNodeFetchBinding__0234065633(state, value_230, True)
                        value_229 = value_231
                    else:
                        value_232 = local_t2p_l62_b3013a9588_225
                        value_233 = value_232 == "Uint8Array"
                        if value_233:
                            value_235 = unit_cda52676dcd1.fn_t2p_rt_node_web_crypto_ts_jsNodeUint8Arr_1a7deb9ec8(state)
                            value_234 = value_235
                        else:
                            value_236 = local_t2p_l62_b3013a9588_225
                            value_237 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, value_236, True)
                            value_234 = value_237
                        value_229 = value_234
                    local_t2p_l63_db453540ac_237 = value_229
                    value_239 = local_t2p_l43_afdf41e8b9_68
                    if value_239.tag != 7:
                        raise PortableFault(1, None)
                    value_240 = (value_239._payload[0] if type(value_239._payload) is tuple else value_239._payload[0].get())
                    value_241 = local_t2p_l62_b3013a9588_225
                    value_242 = local_t2p_l63_db453540ac_237
                    value_243 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_240, value_241, value_242, False, True, True, True)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_244 = local_t2p_l61_2f58a2b6a6_210
                    value_245 = value_244 + 1.0
                    local_t2p_l61_2f58a2b6a6_210 = value_245
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_246 = local_t2p_l34_ff37ecc8ca_1
        value_247 = value_246.tag
        value_248 = value_247 != 0
        if value_248:
            value_249 = local_t2p_l43_afdf41e8b9_68
            value_250 = local_t2p_l34_ff37ecc8ca_1
            value_251 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_249, "setTimeout", value_250, True)
            value_252 = local_t2p_l43_afdf41e8b9_68
            value_253 = local_t2p_l35_b2aa569bbd_2
            value_254 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_252, "clearTimeout", value_253, True)
        else:
            pass
        value_255 = local_t2p_l43_afdf41e8b9_68
        value_256 = local_t2p_l43_afdf41e8b9_68
        value_257 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_255, "globalThis", value_256, True)
        value_258 = local_t2p_l43_afdf41e8b9_68
        value_259 = local_t2p_l46_1d7e83e9bb_80
        value_260 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_258, "process", value_259, True)
        value_261 = local_t2p_l43_afdf41e8b9_68
        value_262 = local_t2p_l49_dfa465f779_89
        if value_262 is None:
            raise PortableFault(1, None)
        value_263 = value_262._value if not value_262._state else value_262.get()
        value_264 = (value_263._fields[0].get() if value_263._addressed & (1 << 0) else value_263._fields[0])
        value_265 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_261, "URL", value_264, True)
        value_266 = local_t2p_l43_afdf41e8b9_68
        if 0.0 == 0.0:
            value_267 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
        else:
            value_267 = 0.0 / 0.0
        value_268 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_267, True)
        value_269 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_266, "NaN", value_268, True)
        value_270 = local_t2p_l43_afdf41e8b9_68
        if 0.0 == 0.0:
            value_271 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_271 = 1.0 / 0.0
        value_272 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_271, True)
        value_273 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_270, "Infinity", value_272, True)
        value_274 = local_t2p_l45_43479e4ff3_77
        value_275 = local_t2p_l33_2273933e52_0
        value_276 = _Cell(value_275)
        def value_277(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_278 = capture0._value if not capture0._state else capture0.get()
                value_279 = _Cell(value_278)
                return value_277(value_279)
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7), (state, capture0,))
        value_280 = value_277(value_276)
        value_281 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, "getAppPath", value_280, True)
        value_282 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_274, "getAppPath", value_281, True)
        value_283 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, "BrowserWindow", True)
        local_t2p_l64_adcd6ff785_283 = value_283
        value_285 = local_t2p_l56_3eec12e389_122
        value_286 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec(state, value_285, True)
        local_t2p_l65_f9c133897b_286 = value_286
        value_288 = local_t2p_l64_adcd6ff785_283
        if value_288 is None:
            raise PortableFault(1, None)
        value_289 = value_288._value if not value_288._state else value_288.get()
        value_290 = (value_289._fields[0].get() if value_289._addressed & (1 << 0) else value_289._fields[0])
        value_291 = local_t2p_l64_adcd6ff785_283
        if value_291 is None:
            raise PortableFault(1, None)
        value_292 = value_291._value if not value_291._state else value_291.get()
        value_293 = (value_292._fields[1].get() if value_292._addressed & (1 << 1) else value_292._fields[1])
        def value_294():
            def invoke(argument0, argument1):
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_294()
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3), (state, ))
        value_295 = value_294()
        value_296 = local_t2p_l59_1390630493_173
        value_297 = _Cell(value_296)
        def value_298(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_299 = capture0._value if not capture0._state else capture0.get()
                value_300 = _Cell(value_299)
                return value_298(value_300)
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa), (state, capture0,))
        value_301 = value_298(value_297)
        value_302 = local_t2p_l64_adcd6ff785_283
        if value_302 is None:
            raise PortableFault(1, None)
        value_303 = value_302._value if not value_302._state else value_302.get()
        value_304 = (value_303._fields[2].get() if value_303._addressed & (1 << 2) else value_303._fields[2])
        value_305 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_290, value_293, value_295, value_301, value_304, True)
        local_t2p_l66_5e235f308e_305 = value_305
        value_307 = local_t2p_l66_5e235f308e_305
        value_308 = value_307.tag
        value_309 = value_308 == 7
        if value_309:
            value_310 = local_t2p_l66_5e235f308e_305
            if value_310.tag != 7:
                raise PortableFault(1, None)
            value_311 = (value_310._payload[0] if type(value_310._payload) is tuple else value_310._payload[0].get())
            value_312 = local_t2p_l65_f9c133897b_286
            value_313 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_311, "prototype", value_312, False, False, False, True)
        else:
            pass
        value_314 = local_t2p_l65_f9c133897b_286
        value_315 = local_t2p_l66_5e235f308e_305
        value_316 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_314, "constructor", value_315, True)
        value_317 = None
        try:
            value_319 = local_t2p_l59_1390630493_173
            if value_319 is None:
                raise PortableFault(1, None)
            value_320 = value_319._value if not value_319._state else value_319.get()
            value_318 = value_320
        except PortableFault as value_321:
            value_317 = value_321
            value_318 = None
        value_322 = local_t2p_l66_5e235f308e_305
        if value_317 is not None:
            raise value_317
        value_318._cell(2).value = value_322
        value_323 = local_t2p_l59_1390630493_173
        return value_323
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ts_jsElectronMainSt_1b25fb540d(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainSt_1b25fb540d"
    if not _by_value:
        local_t2p_l67_c324e1f797_0 = local_t2p_l67_c324e1f797_0._value if not local_t2p_l67_c324e1f797_0._state else local_t2p_l67_c324e1f797_0.get()
        local_t2p_l68_7c1e8a52bd_1 = local_t2p_l68_7c1e8a52bd_1._value if not local_t2p_l68_7c1e8a52bd_1._state else local_t2p_l68_7c1e8a52bd_1.get()
    try:
        value_3 = local_t2p_l67_c324e1f797_0
        value_4 = local_t2p_l68_7c1e8a52bd_1
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke():
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735(state, capture0)
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba(state, value_3, value_9, True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ts_jsElectronMainAt_cbc7641560(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainAt_cbc7641560"
    if not _by_value:
        local_t2p_l70_df915044d4_1 = local_t2p_l70_df915044d4_1._value if not local_t2p_l70_df915044d4_1._state else local_t2p_l70_df915044d4_1.get()
        local_t2p_l71_410ee583b3_2 = local_t2p_l71_410ee583b3_2._value if not local_t2p_l71_410ee583b3_2._state else local_t2p_l71_410ee583b3_2.get()
    try:
        value_4 = local_t2p_l70_df915044d4_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[8].get() if value_5._addressed & (1 << 8) else value_5._fields[8])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = local_t2p_l71_410ee583b3_2
        value_9 = value_7.capacity
        try:
            value_7.cells.append(_Cell(value_8))
            value_10 = len(value_7.cells)
            value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
            if value_7.capacity != value_9:
                value_7.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028"
    if not _by_value:
        local_t2p_l72_8a8b358134_0 = local_t2p_l72_8a8b358134_0._value if not local_t2p_l72_8a8b358134_0._state else local_t2p_l72_8a8b358134_0.get()
        local_t2p_l73_0c46b7f83c_1 = local_t2p_l73_0c46b7f83c_1._value if not local_t2p_l73_0c46b7f83c_1._state else local_t2p_l73_0c46b7f83c_1.get()
        local_t2p_l74_dfd2936577_2 = local_t2p_l74_dfd2936577_2._value if not local_t2p_l74_dfd2936577_2._state else local_t2p_l74_dfd2936577_2.get()
        local_t2p_l75_8904cfc5f1_3 = local_t2p_l75_8904cfc5f1_3._value if not local_t2p_l75_8904cfc5f1_3._state else local_t2p_l75_8904cfc5f1_3.get()
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028, unit_c790a5ee1f15
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028:
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028 = True
    try:
        value_5 = local_t2p_l72_8a8b358134_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
        value_8 = local_t2p_l74_dfd2936577_2
        value_9 = local_t2p_l75_8904cfc5f1_3
        value_10 = local_t2p_l73_0c46b7f83c_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
        value_13 = local_t2p_l73_0c46b7f83c_1
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
        value_16 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2(state, value_7, value_8, value_9, value_12, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9"
    if not _by_value:
        local_t2p_l76_7abea40ec6_0 = local_t2p_l76_7abea40ec6_0._value if not local_t2p_l76_7abea40ec6_0._state else local_t2p_l76_7abea40ec6_0.get()
        local_t2p_l77_93acd82ba8_1 = local_t2p_l77_93acd82ba8_1._value if not local_t2p_l77_93acd82ba8_1._state else local_t2p_l77_93acd82ba8_1.get()
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9, unit_583df7cec974, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9 = True
    try:
        value_3 = local_t2p_l77_93acd82ba8_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
        if value_5:
            raise _Return(None)
        else:
            pass
        value_6 = None
        try:
            value_8 = local_t2p_l77_93acd82ba8_1
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_7 = value_9
        except PortableFault as value_10:
            value_6 = value_10
            value_7 = None
        if value_6 is not None:
            raise value_6
        value_7._cell(4).value = True
        value_11 = local_t2p_l76_7abea40ec6_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[22].get() if value_12._addressed & (1 << 22) else value_12._fields[22])
        value_14 = value_13.tag
        value_15 = value_14 == 1
        if value_15:
            value_16 = None
            try:
                try:
                    value_18 = local_t2p_l76_7abea40ec6_0
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_20 = (value_19._fields[22].get() if value_19._addressed & (1 << 22) else value_19._fields[22])
                    value_21 = local_t2p_l77_93acd82ba8_1
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21._value if not value_21._state else value_21.get()
                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                    value_24 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269(state, value_20, value_23, "closed", True)
                except _Thrown as value_17:
                    raise
            except BaseException as value_17:
                value_16 = value_17
            if not isinstance(value_16, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_16):
                        value_25 = local_t2p_l76_7abea40ec6_0
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25._value if not value_25._state else value_25.get()
                        value_27 = (value_26._fields[22].get() if value_26._addressed & (1 << 22) else value_26._fields[22])
                        value_28 = local_t2p_l77_93acd82ba8_1
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28._value if not value_28._state else value_28.get()
                        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                        value_31 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_e21e0aa7ae(state, value_27, value_30, True)
                        def value_32():
                            nonlocal local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1
                            local_t2p_l78_74f2c69a00_32 = 0.0
                            while True:
                                value_34 = local_t2p_l78_74f2c69a00_32
                                value_35 = local_t2p_l76_7abea40ec6_0
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35._value if not value_35._state else value_35.get()
                                value_37 = (value_36._fields[8].get() if value_36._addressed & (1 << 8) else value_36._fields[8])
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37._value if not value_37._state else value_37.get()
                                value_39 = len(value_38.cells)
                                value_40 = int(value_39) & ((1 << 64) - 1)
                                value_41 = float(value_40)
                                value_42 = value_34 < value_41
                                value_43 = value_42
                                if not value_43:
                                    break
                                try:
                                    value_44 = local_t2p_l76_7abea40ec6_0
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44._value if not value_44._state else value_44.get()
                                    value_46 = (value_45._fields[8].get() if value_45._addressed & (1 << 8) else value_45._fields[8])
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46._value if not value_46._state else value_46.get()
                                    value_48 = local_t2p_l78_74f2c69a00_32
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
                                    value_51 = value_47.cells[value_50]
                                    value_51 = value_51._value if not value_51._state else value_51.get()
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51._value if not value_51._state else value_51.get()
                                    value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                                    value_54 = local_t2p_l77_93acd82ba8_1
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54._value if not value_54._state else value_54.get()
                                    value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                    value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_53, value_56, True)
                                    if value_57:
                                        value_58 = local_t2p_l78_74f2c69a00_32
                                        local_t2p_l79_e582939d8a_58 = value_58
                                        while True:
                                            value_60 = local_t2p_l79_e582939d8a_58
                                            value_61 = value_60 + 1.0
                                            value_62 = local_t2p_l76_7abea40ec6_0
                                            if value_62 is None:
                                                raise PortableFault(1, None)
                                            value_63 = value_62._value if not value_62._state else value_62.get()
                                            value_64 = (value_63._fields[8].get() if value_63._addressed & (1 << 8) else value_63._fields[8])
                                            if value_64 is None:
                                                raise PortableFault(1, None)
                                            value_65 = value_64._value if not value_64._state else value_64.get()
                                            value_66 = len(value_65.cells)
                                            value_67 = int(value_66) & ((1 << 64) - 1)
                                            value_68 = float(value_67)
                                            value_69 = value_61 < value_68
                                            value_70 = value_69
                                            if not value_70:
                                                break
                                            try:
                                                value_71 = None
                                                try:
                                                    value_73 = local_t2p_l76_7abea40ec6_0
                                                    if value_73 is None:
                                                        raise PortableFault(1, None)
                                                    value_74 = value_73._value if not value_73._state else value_73.get()
                                                    value_75 = (value_74._fields[8].get() if value_74._addressed & (1 << 8) else value_74._fields[8])
                                                    if value_75 is None:
                                                        raise PortableFault(1, None)
                                                    value_76 = value_75._value if not value_75._state else value_75.get()
                                                    value_72 = value_76
                                                except PortableFault as value_77:
                                                    value_71 = value_77
                                                    value_72 = None
                                                value_78 = local_t2p_l79_e582939d8a_58
                                                value_79 = value_78
                                                if math.isnan(value_79):
                                                    value_79 = 0
                                                elif math.isinf(value_79):
                                                    value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                                                else:
                                                    value_79 = int(value_79)
                                                value_80 = int(value_79) & ((1 << 64) - 1)
                                                value_81 = local_t2p_l76_7abea40ec6_0
                                                if value_81 is None:
                                                    raise PortableFault(1, None)
                                                value_82 = value_81._value if not value_81._state else value_81.get()
                                                value_83 = (value_82._fields[8].get() if value_82._addressed & (1 << 8) else value_82._fields[8])
                                                if value_83 is None:
                                                    raise PortableFault(1, None)
                                                value_84 = value_83._value if not value_83._state else value_83.get()
                                                value_85 = local_t2p_l79_e582939d8a_58
                                                value_86 = value_85 + 1.0
                                                value_87 = value_86
                                                if math.isnan(value_87):
                                                    value_87 = 0
                                                elif math.isinf(value_87):
                                                    value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                                                else:
                                                    value_87 = int(value_87)
                                                value_88 = int(value_87) & ((1 << 64) - 1)
                                                if value_88 < 0 or value_88 >= len(value_84.cells):
                                                    raise PortableFault(1, None)
                                                value_89 = value_84.cells[value_88]
                                                value_89 = value_89._value if not value_89._state else value_89.get()
                                                if value_71 is not None:
                                                    raise value_71
                                                if value_80 < 0 or value_80 >= len(value_72.cells):
                                                    raise PortableFault(1, None)
                                                value_72.cells[value_80].value = value_89
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                value_90 = local_t2p_l79_e582939d8a_58
                                                value_91 = value_90 + 1.0
                                                local_t2p_l79_e582939d8a_58 = value_91
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                        value_92 = local_t2p_l76_7abea40ec6_0
                                        if value_92 is None:
                                            raise PortableFault(1, None)
                                        value_93 = value_92._value if not value_92._state else value_92.get()
                                        value_94 = (value_93._fields[8].get() if value_93._addressed & (1 << 8) else value_93._fields[8])
                                        if value_94 is None:
                                            raise PortableFault(1, None)
                                        value_95 = value_94._value if not value_94._state else value_94.get()
                                        value_96 = len(value_95.cells)
                                        value_97 = int(value_96) & ((1 << 64) - 1)
                                        value_98 = value_97 > 0
                                        if value_98:
                                            value_99 = local_t2p_l76_7abea40ec6_0
                                            if value_99 is None:
                                                raise PortableFault(1, None)
                                            value_100 = value_99._value if not value_99._state else value_99.get()
                                            value_101 = (value_100._fields[8].get() if value_100._addressed & (1 << 8) else value_100._fields[8])
                                            value_102 = local_t2p_l76_7abea40ec6_0
                                            if value_102 is None:
                                                raise PortableFault(1, None)
                                            value_103 = value_102._value if not value_102._state else value_102.get()
                                            value_104 = (value_103._fields[8].get() if value_103._addressed & (1 << 8) else value_103._fields[8])
                                            if value_104 is None:
                                                raise PortableFault(1, None)
                                            value_105 = value_104._value if not value_104._state else value_104.get()
                                            value_106 = len(value_105.cells)
                                            value_107 = int(value_106) & ((1 << 64) - 1)
                                            value_108 = value_107 - 1
                                            value_109 = int(value_108) & ((1 << 64) - 1)
                                            if value_101 is None:
                                                raise PortableFault(1, None)
                                            value_110 = value_101._value if not value_101._state else value_101.get()
                                            if value_109 < 0 or value_109 > len(value_110.cells):
                                                raise PortableFault(1, None)
                                            for value_111 in value_110.cells[value_109:]:
                                                value_111.clear()
                                            del value_110.cells[value_109:]
                                        else:
                                            pass
                                        raise _Break()
                                    else:
                                        pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    value_112 = local_t2p_l78_74f2c69a00_32
                                    value_113 = value_112 + 1.0
                                    local_t2p_l78_74f2c69a00_32 = value_113
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                        value_32()
                except BaseException as value_17:
                    value_16 = value_17
            if value_16 is not None:
                raise value_16
            raise _Return(None)
        else:
            pass
        value_114 = local_t2p_l76_7abea40ec6_0
        if value_114 is None:
            raise PortableFault(1, None)
        value_115 = value_114._value if not value_114._state else value_114.get()
        value_116 = (value_115._fields[5].get() if value_115._addressed & (1 << 5) else value_115._fields[5])
        if value_116 is None:
            raise PortableFault(1, None)
        value_117 = value_116._value if not value_116._state else value_116.get()
        value_118 = (value_117._fields[0].get() if value_117._addressed & (1 << 0) else value_117._fields[0])
        value_119 = local_t2p_l77_93acd82ba8_1
        value_120 = _Cell(value_119)
        def value_121(capture0):
            def invoke():
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80(state, capture0)
            def clone():
                value_122 = capture0._value if not capture0._state else capture0.get()
                value_123 = _Cell(value_122)
                return value_121(value_123)
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80), (state, capture0,))
        value_124 = value_121(value_120)
        if value_118 is None:
            raise PortableFault(1, None)
        value_125 = value_118.invoke(value_124)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8"
    if not _by_value:
        local_t2p_l80_57d75c6e32_0 = local_t2p_l80_57d75c6e32_0._value if not local_t2p_l80_57d75c6e32_0._state else local_t2p_l80_57d75c6e32_0.get()
        local_t2p_l81_ac80d6242e_1 = local_t2p_l81_ac80d6242e_1._value if not local_t2p_l81_ac80d6242e_1._state else local_t2p_l81_ac80d6242e_1.get()
        local_t2p_l82_620cd159b2_2 = local_t2p_l82_620cd159b2_2._value if not local_t2p_l82_620cd159b2_2._state else local_t2p_l82_620cd159b2_2.get()
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8, unit_583df7cec974
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8 = True
    try:
        value_4 = local_t2p_l80_57d75c6e32_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[23].get() if value_5._addressed & (1 << 23) else value_5._fields[23])
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l81_ac80d6242e_1
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
            value_11 = not (value_10)
            value_7 = value_11
        if value_7:
            value_12 = local_t2p_l80_57d75c6e32_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[22].get() if value_13._addressed & (1 << 22) else value_13._fields[22])
            value_15 = local_t2p_l81_ac80d6242e_1
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
            value_18 = local_t2p_l82_620cd159b2_2
            if value_18:
                value_19 = "enter-full-screen"
            else:
                value_19 = "leave-full-screen"
            value_20 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269(state, value_14, value_17, value_19, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3(state, local_t2p_l83_8862fa430a_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3, unit_0b3ca18efdac, unit_3d3b7cf4586c, unit_3eb77e304436, unit_4af26af0e95d, unit_583df7cec974, unit_6cd19567df97, unit_7b538c3c2577, unit_8a4da01f0481, unit_94fcf8ebe408, unit_99ce90b43d1a, unit_a2eb108baab0, unit_c790a5ee1f15, unit_d31aac0c3202
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3:
        from pcc_electron.runtime.units.runtime_source import electron_theme_376882be75 as unit_0b3ca18efdac
        from pcc_electron.runtime.units.runtime_source import electron_session_f1f64b73b0 as unit_3d3b7cf4586c
        from pcc_electron.runtime.units.runtime_source import electron_media_preferences_411700423f as unit_3eb77e304436
        from pcc_electron.runtime.units.runtime_source import electron_shell_835778eeb0 as unit_4af26af0e95d
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_electron.runtime.units.runtime_source import electron_power_d50c9e9ebc as unit_6cd19567df97
        from pcc_electron.runtime.units.runtime_source import electron_dialog_7b1d0d10e9 as unit_7b538c3c2577
        from pcc_electron.runtime.units.runtime_source import electron_native_image_f7016707c9 as unit_8a4da01f0481
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_electron.runtime.units.runtime_source import electron_clipboard_08d40eb3ec as unit_99ce90b43d1a
        from pcc_electron.runtime.units.runtime_source import electron_tray_e81b3e9854 as unit_a2eb108baab0
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        from pcc_electron.runtime.units.runtime_source import electron_protocol_3bee5fda53 as unit_d31aac0c3202
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3 = True
    try:
        value_2 = local_t2p_l83_8862fa430a_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[23].get() if value_3._addressed & (1 << 23) else value_3._fields[23])
        value_5 = not (value_4)
        if value_5:
            raise _Return(None)
        else:
            pass
        value_6 = None
        try:
            value_8 = local_t2p_l83_8862fa430a_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_7 = value_9
        except PortableFault as value_10:
            value_6 = value_10
            value_7 = None
        if value_6 is not None:
            raise value_6
        value_7._cell(23).value = False
        value_11 = None
        try:
            value_13 = local_t2p_l83_8862fa430a_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_12 = value_14
        except PortableFault as value_15:
            value_11 = value_15
            value_12 = None
        value_16 = _Vector([], 0)
        local_t2p_l84_b80febd6a6_16 = _Cell(value_16)
        value_18 = local_t2p_l84_b80febd6a6_16
        value_19 = value_18
        if value_11 is not None:
            raise value_11
        value_12._cell(8).value = value_19
        value_20 = local_t2p_l83_8862fa430a_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[19].get() if value_21._addressed & (1 << 19) else value_21._fields[19])
        value_23 = unit_a2eb108baab0.fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_dbafe8c7d4(state, value_22, True)
        local_t2p_l85_d19e62c43f_23 = value_23
        value_25 = local_t2p_l83_8862fa430a_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[18].get() if value_26._addressed & (1 << 18) else value_26._fields[18])
        value_28 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_49a5e03ff7(state, value_27, True)
        local_t2p_l86_e42fdd540d_28 = value_28
        value_30 = local_t2p_l83_8862fa430a_0
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[17].get() if value_31._addressed & (1 << 17) else value_31._fields[17])
        value_33 = unit_6cd19567df97.fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b(state, value_32, True)
        local_t2p_l87_b8501ed3b0_33 = value_33
        value_35 = local_t2p_l83_8862fa430a_0
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[20].get() if value_36._addressed & (1 << 20) else value_36._fields[20])
        value_38 = unit_0b3ca18efdac.fn_t2p_rt_electron_theme_ts_jsElectronTheme_b769d004e5(state, value_37, True)
        local_t2p_l88_53a4f681e3_38 = value_38
        value_40 = local_t2p_l83_8862fa430a_0
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = (value_41._fields[12].get() if value_41._addressed & (1 << 12) else value_41._fields[12])
        value_43 = unit_3d3b7cf4586c.fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef(state, value_42, True)
        local_t2p_l89_8ab40717a2_43 = value_43
        value_45 = local_t2p_l83_8862fa430a_0
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = (value_46._fields[13].get() if value_46._addressed & (1 << 13) else value_46._fields[13])
        value_48 = unit_3eb77e304436.fn_t2p_rt_electron_media_preferences_ts_jsM_8b5a0fc3ca(state, value_47, True)
        local_t2p_l90_7eadb0def4_48 = value_48
        value_50 = local_t2p_l83_8862fa430a_0
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = (value_51._fields[11].get() if value_51._addressed & (1 << 11) else value_51._fields[11])
        value_53 = unit_d31aac0c3202.fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0(state, value_52, True)
        local_t2p_l91_73f9084c56_53 = value_53
        value_55 = local_t2p_l83_8862fa430a_0
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[14].get() if value_56._addressed & (1 << 14) else value_56._fields[14])
        value_58 = unit_4af26af0e95d.fn_t2p_rt_electron_shell_ts_jsElectronShell_eb294747f4(state, value_57, True)
        local_t2p_l92_887e886a3b_58 = value_58
        value_60 = local_t2p_l83_8862fa430a_0
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[22].get() if value_61._addressed & (1 << 22) else value_61._fields[22])
        value_63 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_ea18daa1e5(state, value_62, True)
        local_t2p_l93_bae8f70828_63 = value_63
        value_65 = local_t2p_l83_8862fa430a_0
        if value_65 is None:
            raise PortableFault(1, None)
        value_66 = value_65._value if not value_65._state else value_65.get()
        value_67 = (value_66._fields[6].get() if value_66._addressed & (1 << 6) else value_66._fields[6])
        value_68 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMainRet_8e18163d79(state, value_67, True)
        value_69 = local_t2p_l83_8862fa430a_0
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = (value_70._fields[9].get() if value_70._addressed & (1 << 9) else value_70._fields[9])
        value_72 = unit_99ce90b43d1a.fn_t2p_rt_electron_clipboard_ts_jsElectronC_0dcbf53233(state, value_71, True)
        value_73 = local_t2p_l83_8862fa430a_0
        if value_73 is None:
            raise PortableFault(1, None)
        value_74 = value_73._value if not value_73._state else value_73.get()
        value_75 = (value_74._fields[10].get() if value_74._addressed & (1 << 10) else value_74._fields[10])
        value_76 = unit_7b538c3c2577.fn_t2p_rt_electron_dialog_ts_jsElectronDial_2bb13bbb8b(state, value_75, True)
        value_77 = local_t2p_l83_8862fa430a_0
        if value_77 is None:
            raise PortableFault(1, None)
        value_78 = value_77._value if not value_77._state else value_77.get()
        value_79 = (value_78._fields[16].get() if value_78._addressed & (1 << 16) else value_78._fields[16])
        value_80 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b(state, value_79, True)
        value_81 = None
        try:
            try:
                value_83 = local_t2p_l85_d19e62c43f_23
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.invoke()
            except _Thrown as value_82:
                raise
        except BaseException as value_82:
            value_81 = value_82
        if not isinstance(value_81, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_81):
                    value_85 = None
                    try:
                        try:
                            def value_87():
                                nonlocal local_t2p_l83_8862fa430a_0
                                value_88 = local_t2p_l86_e42fdd540d_28
                                if value_88 is None:
                                    raise PortableFault(1, None)
                                value_89 = value_88.invoke()
                            value_87()
                        except _Thrown as value_86:
                            raise
                    except BaseException as value_86:
                        value_85 = value_86
                    if not isinstance(value_85, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_85):
                                def value_90():
                                    nonlocal local_t2p_l83_8862fa430a_0
                                    value_91 = None
                                    try:
                                        try:
                                            value_93 = local_t2p_l87_b8501ed3b0_33
                                            if value_93 is None:
                                                raise PortableFault(1, None)
                                            value_94 = value_93.invoke()
                                        except _Thrown as value_92:
                                            raise
                                    except BaseException as value_92:
                                        value_91 = value_92
                                    if not isinstance(value_91, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_91):
                                                value_95 = None
                                                try:
                                                    try:
                                                        value_97 = local_t2p_l88_53a4f681e3_38
                                                        if value_97 is None:
                                                            raise PortableFault(1, None)
                                                        value_98 = value_97.invoke()
                                                    except _Thrown as value_96:
                                                        raise
                                                except BaseException as value_96:
                                                    value_95 = value_96
                                                if not isinstance(value_95, (_Exit, _Abort)):
                                                    try:
                                                        with _Unwinding(state, value_95):
                                                            value_99 = None
                                                            try:
                                                                try:
                                                                    def value_101():
                                                                        nonlocal local_t2p_l83_8862fa430a_0
                                                                        value_102 = local_t2p_l89_8ab40717a2_43
                                                                        if value_102 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_103 = value_102.invoke()
                                                                    value_101()
                                                                except _Thrown as value_100:
                                                                    raise
                                                            except BaseException as value_100:
                                                                value_99 = value_100
                                                            if not isinstance(value_99, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_99):
                                                                        def value_104():
                                                                            nonlocal local_t2p_l83_8862fa430a_0
                                                                            value_105 = None
                                                                            try:
                                                                                try:
                                                                                    value_107 = local_t2p_l90_7eadb0def4_48
                                                                                    if value_107 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_108 = value_107.invoke()
                                                                                except _Thrown as value_106:
                                                                                    raise
                                                                            except BaseException as value_106:
                                                                                value_105 = value_106
                                                                            if not isinstance(value_105, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_105):
                                                                                        value_109 = None
                                                                                        try:
                                                                                            try:
                                                                                                value_111 = local_t2p_l91_73f9084c56_53
                                                                                                if value_111 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_112 = value_111.invoke()
                                                                                            except _Thrown as value_110:
                                                                                                raise
                                                                                        except BaseException as value_110:
                                                                                            value_109 = value_110
                                                                                        if not isinstance(value_109, (_Exit, _Abort)):
                                                                                            try:
                                                                                                with _Unwinding(state, value_109):
                                                                                                    value_113 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            def value_115():
                                                                                                                nonlocal local_t2p_l83_8862fa430a_0
                                                                                                                value_116 = local_t2p_l92_887e886a3b_58
                                                                                                                if value_116 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_117 = value_116.invoke()
                                                                                                            value_115()
                                                                                                        except _Thrown as value_114:
                                                                                                            raise
                                                                                                    except BaseException as value_114:
                                                                                                        value_113 = value_114
                                                                                                    if not isinstance(value_113, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_113):
                                                                                                                def value_118():
                                                                                                                    nonlocal local_t2p_l83_8862fa430a_0
                                                                                                                    value_119 = local_t2p_l93_bae8f70828_63
                                                                                                                    if value_119 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_120 = value_119.invoke()
                                                                                                                value_118()
                                                                                                        except BaseException as value_114:
                                                                                                            value_113 = value_114
                                                                                                    if value_113 is not None:
                                                                                                        raise value_113
                                                                                            except BaseException as value_110:
                                                                                                value_109 = value_110
                                                                                        if value_109 is not None:
                                                                                            raise value_109
                                                                                except BaseException as value_106:
                                                                                    value_105 = value_106
                                                                            if value_105 is not None:
                                                                                raise value_105
                                                                        value_104()
                                                                except BaseException as value_100:
                                                                    value_99 = value_100
                                                            if value_99 is not None:
                                                                raise value_99
                                                    except BaseException as value_96:
                                                        value_95 = value_96
                                                if value_95 is not None:
                                                    raise value_95
                                        except BaseException as value_92:
                                            value_91 = value_92
                                    if value_91 is not None:
                                        raise value_91
                                value_90()
                        except BaseException as value_86:
                            value_85 = value_86
                    if value_85 is not None:
                        raise value_85
            except BaseException as value_82:
                value_81 = value_82
        if value_81 is not None:
            raise value_81
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ts_t2p_static_fn_40_330be6fe1a(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_40_330be6fe1a"
    if not _by_value:
        local_t2p_l94_457d2acd90_0 = local_t2p_l94_457d2acd90_0._value if not local_t2p_l94_457d2acd90_0._state else local_t2p_l94_457d2acd90_0.get()
        local_t2p_l95_83189293b8_1 = local_t2p_l95_83189293b8_1._value if not local_t2p_l95_83189293b8_1._state else local_t2p_l95_83189293b8_1.get()
    try:
        value_3 = local_t2p_l94_457d2acd90_0
        value_4 = local_t2p_l95_83189293b8_1
        value_5 = fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8(state, local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8"
    if not _by_value:
        local_t2p_l96_15cb31a92e_0 = local_t2p_l96_15cb31a92e_0._value if not local_t2p_l96_15cb31a92e_0._state else local_t2p_l96_15cb31a92e_0.get()
        local_t2p_l97_710aa6b62f_1 = local_t2p_l97_710aa6b62f_1._value if not local_t2p_l97_710aa6b62f_1._state else local_t2p_l97_710aa6b62f_1.get()
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8 = True
    try:
        value_3 = local_t2p_l96_15cb31a92e_0
        value_4 = _Cell(value_3)
        def value_5(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_main_ts_t2p_static_fn_40_330be6fe1a(state, capture0, _Cell(argument1))
            def clone():
                value_6 = capture0._value if not capture0._state else capture0.get()
                value_7 = _Cell(value_6)
                return value_5(value_7)
            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_40_330be6fe1a, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_40_330be6fe1a), (state, capture0,))
        value_8 = value_5(value_4)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(value_8)
        local_t2p_l98_fb80d8a83a_9 = _Cell(value_9)
        value_11 = local_t2p_l98_fb80d8a83a_9
        value_12 = value_11
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, value_12, True)
        local_t2p_l99_92f082e013_13 = value_13
        value_15 = None
        try:
            try:
                value_17 = local_t2p_l97_710aa6b62f_1
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.invoke()
                raise _Return(value_18)
            except _Thrown as value_16:
                raise
        except BaseException as value_16:
            value_15 = value_16
        if not isinstance(value_15, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_15):
                    value_19 = local_t2p_l99_92f082e013_13
                    value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, value_19, True)
            except BaseException as value_16:
                value_15 = value_16
        if value_15 is not None:
            raise value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8"
    if not _by_value:
        local_t2p_l100_b145b592de_0 = local_t2p_l100_b145b592de_0._value if not local_t2p_l100_b145b592de_0._state else local_t2p_l100_b145b592de_0.get()
        local_t2p_l101_11840e347f_1 = local_t2p_l101_11840e347f_1._value if not local_t2p_l101_11840e347f_1._state else local_t2p_l101_11840e347f_1.get()
        local_t2p_l102_cfdbf1cea5_2 = local_t2p_l102_cfdbf1cea5_2._value if not local_t2p_l102_cfdbf1cea5_2._state else local_t2p_l102_cfdbf1cea5_2.get()
    try:
        value_4 = local_t2p_l102_cfdbf1cea5_2
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l100_b145b592de_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[7].get() if value_9._addressed & (1 << 7) else value_9._fields[7])
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
            value_13 = local_t2p_l101_11840e347f_1
            if value_12 is None:
                raise PortableFault(1, None)
            value_14 = value_12.invoke(value_13)
            value_7 = value_14
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27"
    if not _by_value:
        local_t2p_l103_c6600a5705_0 = local_t2p_l103_c6600a5705_0._value if not local_t2p_l103_c6600a5705_0._state else local_t2p_l103_c6600a5705_0.get()
        local_t2p_l104_7e36effbcb_1 = local_t2p_l104_7e36effbcb_1._value if not local_t2p_l104_7e36effbcb_1._state else local_t2p_l104_7e36effbcb_1.get()
        local_t2p_l105_94afa48e74_2 = local_t2p_l105_94afa48e74_2._value if not local_t2p_l105_94afa48e74_2._state else local_t2p_l105_94afa48e74_2.get()
        local_t2p_l106_ce297db04e_3 = local_t2p_l106_ce297db04e_3._value if not local_t2p_l106_ce297db04e_3._state else local_t2p_l106_ce297db04e_3.get()
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27 = True
    try:
        value_5 = local_t2p_l105_94afa48e74_2
        value_6 = local_t2p_l103_c6600a5705_0
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_5, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l106_ce297db04e_3
            value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
            value_12 = fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09(state, value_11, "event", True)
            value_13 = value_12 != "closed"
            value_9 = value_13
        value_14 = value_9
        if not value_9:
            value_15 = local_t2p_l106_ce297db04e_3
            value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
            value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_16, True)
            value_18 = not (value_17)
            value_14 = value_18
        if value_14:
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: BrowserWindow event selection needs its original protocol", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l104_7e36effbcb_1
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = local_t2p_l106_ce297db04e_3
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = 1.0
        if math.isnan(value_26):
            value_26 = 0
        elif math.isinf(value_26):
            value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
        else:
            value_26 = int(value_26)
        value_27 = int(value_26) & ((1 << 64) - 1)
        if value_27 < 0 or value_27 >= len(value_25.cells):
            raise PortableFault(1, None)
        value_28 = value_25.cells[value_27]
        value_28 = value_28._value if not value_28._state else value_28.get()
        value_29 = value_23.capacity
        try:
            value_23.cells.append(_Cell(value_28))
            value_30 = len(value_23.cells)
            value_23.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
            if value_23.capacity != value_29:
                value_23.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_31 = local_t2p_l103_c6600a5705_0
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17(state, local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3, local_t2p_l111_90fcc95819_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17"
    if not _by_value:
        local_t2p_l107_4e12ac27c8_0 = local_t2p_l107_4e12ac27c8_0._value if not local_t2p_l107_4e12ac27c8_0._state else local_t2p_l107_4e12ac27c8_0.get()
        local_t2p_l108_d9cd7b3475_1 = local_t2p_l108_d9cd7b3475_1._value if not local_t2p_l108_d9cd7b3475_1._state else local_t2p_l108_d9cd7b3475_1.get()
        local_t2p_l109_9cb708f1bd_2 = local_t2p_l109_9cb708f1bd_2._value if not local_t2p_l109_9cb708f1bd_2._state else local_t2p_l109_9cb708f1bd_2.get()
        local_t2p_l110_ea352cdc7a_3 = local_t2p_l110_ea352cdc7a_3._value if not local_t2p_l110_ea352cdc7a_3._state else local_t2p_l110_ea352cdc7a_3.get()
        local_t2p_l111_90fcc95819_4 = local_t2p_l111_90fcc95819_4._value if not local_t2p_l111_90fcc95819_4._state else local_t2p_l111_90fcc95819_4.get()
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17 = True
    try:
        value_6 = local_t2p_l110_ea352cdc7a_3
        value_7 = local_t2p_l109_9cb708f1bd_2
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_6, value_7, True)
        value_9 = not (value_8)
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l111_90fcc95819_4
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = len(value_12.cells)
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = value_15 != 1.0
            value_10 = value_16
        if value_10:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: BrowserWindow.loadFile receiver/options need admission", True)
            return value_17
        else:
            pass
        value_18 = local_t2p_l107_4e12ac27c8_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
        value_23 = local_t2p_l108_d9cd7b3475_1
        value_24 = local_t2p_l111_90fcc95819_4
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = 0.0
        if math.isnan(value_26):
            value_26 = 0
        elif math.isinf(value_26):
            value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
        else:
            value_26 = int(value_26)
        value_27 = int(value_26) & ((1 << 64) - 1)
        if value_27 < 0 or value_27 >= len(value_25.cells):
            raise PortableFault(1, None)
        value_28 = value_25.cells[value_27]
        value_28 = value_28._value if not value_28._state else value_28.get()
        value_29 = fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09(state, value_28, "loadFile", True)
        if value_22 is None:
            raise PortableFault(1, None)
        value_30 = value_22.invoke(value_23, value_29)
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5"
    if not _by_value:
        local_t2p_l112_d2555c70f0_0 = local_t2p_l112_d2555c70f0_0._value if not local_t2p_l112_d2555c70f0_0._state else local_t2p_l112_d2555c70f0_0.get()
        local_t2p_l113_2af19f2002_1 = local_t2p_l113_2af19f2002_1._value if not local_t2p_l113_2af19f2002_1._state else local_t2p_l113_2af19f2002_1.get()
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5 = True
    try:
        value_5 = local_t2p_l112_d2555c70f0_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
        value_10 = local_t2p_l113_2af19f2002_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_11 = value_9.invoke(value_10)
        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5(state, local_t2p_l116_1b5eaeac14_0, local_t2p_l117_eddef7ff3e_1, local_t2p_l118_0f6ac37989_2, local_t2p_l119_ee62bc8e3f_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5"
    if not _by_value:
        local_t2p_l116_1b5eaeac14_0 = local_t2p_l116_1b5eaeac14_0._value if not local_t2p_l116_1b5eaeac14_0._state else local_t2p_l116_1b5eaeac14_0.get()
        local_t2p_l117_eddef7ff3e_1 = local_t2p_l117_eddef7ff3e_1._value if not local_t2p_l117_eddef7ff3e_1._state else local_t2p_l117_eddef7ff3e_1.get()
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5 = True
    try:
        value_5 = local_t2p_l116_1b5eaeac14_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
        value_10 = local_t2p_l117_eddef7ff3e_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_11 = value_9.invoke(value_10)
        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, local_t2p_l124_90f030d837_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777"
    if not _by_value:
        local_t2p_l120_83e9545801_0 = local_t2p_l120_83e9545801_0._value if not local_t2p_l120_83e9545801_0._state else local_t2p_l120_83e9545801_0.get()
        local_t2p_l121_e79894b9e9_1 = local_t2p_l121_e79894b9e9_1._value if not local_t2p_l121_e79894b9e9_1._state else local_t2p_l121_e79894b9e9_1.get()
        local_t2p_l122_6062ad4e09_2 = local_t2p_l122_6062ad4e09_2._value if not local_t2p_l122_6062ad4e09_2._state else local_t2p_l122_6062ad4e09_2.get()
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777 = True
    try:
        value_6 = local_t2p_l122_6062ad4e09_2
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l120_83e9545801_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[7].get() if value_11._addressed & (1 << 7) else value_11._fields[7])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
            value_15 = local_t2p_l121_e79894b9e9_1
            if value_14 is None:
                raise PortableFault(1, None)
            value_16 = value_14.invoke(value_15)
            value_9 = value_16
        value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_9, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e"
    if not _by_value:
        local_t2p_l125_dfc203f750_0 = local_t2p_l125_dfc203f750_0._value if not local_t2p_l125_dfc203f750_0._state else local_t2p_l125_dfc203f750_0.get()
        local_t2p_l127_ca7e0756c7_2 = local_t2p_l127_ca7e0756c7_2._value if not local_t2p_l127_ca7e0756c7_2._state else local_t2p_l127_ca7e0756c7_2.get()
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e = True
    try:
        value_4 = local_t2p_l127_ca7e0756c7_2
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_5, True)
        value_7 = not (value_6)
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: window open handler requires a callable", True)
            return value_8
        else:
            pass
        value_9 = None
        try:
            value_11 = local_t2p_l125_dfc203f750_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        value_14 = local_t2p_l127_ca7e0756c7_2
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = 0.0
        if math.isnan(value_16):
            value_16 = 0
        elif math.isinf(value_16):
            value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
        else:
            value_16 = int(value_16)
        value_17 = int(value_16) & ((1 << 64) - 1)
        if value_17 < 0 or value_17 >= len(value_15.cells):
            raise PortableFault(1, None)
        value_18 = value_15.cells[value_17]
        value_18 = value_18._value if not value_18._state else value_18.get()
        if value_9 is not None:
            raise value_9
        value_10._cell(7).value = value_18
        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa(state, local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa"
    if not _by_value:
        local_t2p_l128_3a025aedb1_0 = local_t2p_l128_3a025aedb1_0._value if not local_t2p_l128_3a025aedb1_0._state else local_t2p_l128_3a025aedb1_0.get()
        local_t2p_l129_56603719a4_1 = local_t2p_l129_56603719a4_1._value if not local_t2p_l129_56603719a4_1._state else local_t2p_l129_56603719a4_1.get()
        local_t2p_l131_8161343142_3 = local_t2p_l131_8161343142_3._value if not local_t2p_l131_8161343142_3._state else local_t2p_l131_8161343142_3.get()
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa = True
    try:
        value_5 = local_t2p_l131_8161343142_3
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09(state, value_6, "webContents event", True)
        value_8 = value_7 != "will-navigate"
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l131_8161343142_3
            value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
            value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_11, True)
            value_13 = not (value_12)
            value_9 = value_13
        if value_9:
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: WebContents event selection needs admission", True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l129_56603719a4_1
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = local_t2p_l131_8161343142_3
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = 1.0
        if math.isnan(value_21):
            value_21 = 0
        elif math.isinf(value_21):
            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
        else:
            value_21 = int(value_21)
        value_22 = int(value_21) & ((1 << 64) - 1)
        if value_22 < 0 or value_22 >= len(value_20.cells):
            raise PortableFault(1, None)
        value_23 = value_20.cells[value_22]
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = value_18.capacity
        try:
            value_18.cells.append(_Cell(value_23))
            value_25 = len(value_18.cells)
            value_18.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
            if value_18.capacity != value_24:
                value_18.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_26 = local_t2p_l128_3a025aedb1_0
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ts_t2p_static_fn_12_f0b2815a60(state, local_t2p_l132_5f21fb8a24_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_12_f0b2815a60"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
    try:
        value_2 = local_t2p_l132_5f21fb8a24_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2.invoke()
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620(state, local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620"
    if not _by_value:
        local_t2p_l133_93c8fd8dd5_0 = local_t2p_l133_93c8fd8dd5_0._value if not local_t2p_l133_93c8fd8dd5_0._state else local_t2p_l133_93c8fd8dd5_0.get()
        local_t2p_l134_a802cd0be7_1 = local_t2p_l134_a802cd0be7_1._value if not local_t2p_l134_a802cd0be7_1._state else local_t2p_l134_a802cd0be7_1.get()
    try:
        value_3 = local_t2p_l133_93c8fd8dd5_0
        value_4 = local_t2p_l134_a802cd0be7_1
        value_5 = fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7(state, local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7"
    if not _by_value:
        local_t2p_l135_096085a258_0 = local_t2p_l135_096085a258_0._value if not local_t2p_l135_096085a258_0._state else local_t2p_l135_096085a258_0.get()
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7 = True
    try:
        value_4 = local_t2p_l135_096085a258_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3 = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: BrowserWindow requires construction", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
        local_t2p_l141_870182163f_1 = local_t2p_l141_870182163f_1._value if not local_t2p_l141_870182163f_1._state else local_t2p_l141_870182163f_1.get()
        local_t2p_l142_7614050236_2 = local_t2p_l142_7614050236_2._value if not local_t2p_l142_7614050236_2._state else local_t2p_l142_7614050236_2.get()
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa = True
    try:
        value_4 = local_t2p_l140_e536a2cffc_0
        value_5 = local_t2p_l142_7614050236_2
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = local_t2p_l141_870182163f_1
        value_8 = fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17(state, value_4, value_6, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735(state, local_t2p_l143_6d81c35155_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735"
    if not _by_value:
        local_t2p_l143_6d81c35155_0 = local_t2p_l143_6d81c35155_0._value if not local_t2p_l143_6d81c35155_0._state else local_t2p_l143_6d81c35155_0.get()
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735 = True
    try:
        value_2 = local_t2p_l143_6d81c35155_0
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_2, True)
        value_4 = local_t2p_l143_6d81c35155_0
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_4, True)
        value_6 = local_t2p_l143_6d81c35155_0
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80(state, local_t2p_l144_afba9a0f90_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80"
    if not _by_value:
        local_t2p_l144_afba9a0f90_0 = local_t2p_l144_afba9a0f90_0._value if not local_t2p_l144_afba9a0f90_0._state else local_t2p_l144_afba9a0f90_0.get()
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80 = True
    try:
        value_2 = local_t2p_l144_afba9a0f90_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
        local_t2p_l145_0cd52f4c23_4 = value_4
        value_6 = None
        try:
            value_8 = local_t2p_l144_afba9a0f90_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_7 = value_9
        except PortableFault as value_10:
            value_6 = value_10
            value_7 = None
        value_11 = _Vector([], 0)
        local_t2p_l146_e0c98ecf34_11 = _Cell(value_11)
        value_13 = local_t2p_l146_e0c98ecf34_11
        value_14 = value_13
        if value_6 is not None:
            raise value_6
        value_7._cell(5).value = value_14
        local_t2p_l147_f90dc91665_14 = 0.0
        while True:
            value_16 = local_t2p_l147_f90dc91665_14
            value_17 = local_t2p_l145_0cd52f4c23_4
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_16 < value_21
            value_23 = value_22
            if not value_23:
                break
            try:
                value_24 = local_t2p_l145_0cd52f4c23_4
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l147_f90dc91665_14
                value_27 = value_26
                if math.isnan(value_27):
                    value_27 = 0
                elif math.isinf(value_27):
                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                else:
                    value_27 = int(value_27)
                value_28 = int(value_27) & ((1 << 64) - 1)
                if value_28 < 0 or value_28 >= len(value_25.cells):
                    raise PortableFault(1, None)
                value_29 = value_25.cells[value_28]
                value_29 = value_29._value if not value_29._state else value_29.get()
                value_30 = local_t2p_l144_afba9a0f90_0
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                value_33 = _Vector([], 0)
                local_t2p_l148_6d4368a803_33 = _Cell(value_33)
                value_35 = local_t2p_l148_6d4368a803_33
                value_36 = value_35
                value_37 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_29, value_32, value_36, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_38 = local_t2p_l147_f90dc91665_14
                value_39 = value_38 + 1.0
                local_t2p_l147_f90dc91665_14 = value_39
            except _Continue:
                continue
            except _Break:
                break
        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ts_active_3755___in_fb9dd6067a(state):
    "Generated function: fn_t2p_rt_electron_main_ts_active_3755___in_fb9dd6067a"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
