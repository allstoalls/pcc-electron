# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_main_ts_JsMainHost_2591__5c912e3f1f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636643631363936653566373437335f73346137333464363136393665343836663733373435663332333533393331"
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

class Type_t2p_rt_electron_main_ts_JsMainWindow_282_e62fa4d878(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636643631363936653566373437335f7334613733346436313639366535373639366536343666373735663332333833323336"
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

class Type_t2p_rt_electron_main_ts_JsElectronMain_3_a92a1f3c45(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636643631363936653566373437335f733461373334353663363536333734373236663665346436313639366535663333333033303337"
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

_linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_1e789cf3c8 = False
def fn_t2p_rt_electron_main_ts_jsWithElectronMa_1e789cf3c8(state, local_t2p_l13666_8bee33cb73_0, local_t2p_l13667_87de3625ca_1):
    "Generated function: fn_t2p_rt_electron_main_ts_jsWithElectronMa_1e789cf3c8"
    global _linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_1e789cf3c8, unit_73e301235121, unit_be1e21d1ef0d
    if not _linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_1e789cf3c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        _linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_1e789cf3c8 = True
    with state._heap.frame(state, (local_t2p_l13666_8bee33cb73_0, local_t2p_l13667_87de3625ca_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13666_8bee33cb73_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[23].get() if value_4._addressed & (1 << 23) else value_4._fields[23])
                value_6 = _roots.keep(not (value_5))
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("t2p: Electron main owner is retired")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                        _roots.operands[-1].append(value_8)
                        raise _Return(value_8)
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = state.global_t2p_rt_electron_main_ts_active_3554____8fda046c2c.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l13666_8bee33cb73_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _roots.keep(value_10.capacity)
                try:
                    value_10.cells.append(_Cell(value_11))
                    value_13 = _roots.keep(len(value_10.cells))
                    value_10.capacity = value_12 if value_13 <= value_12 else max(value_13, max(1, value_12 * 2))
                    if value_10.capacity != value_12:
                        value_10.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_14 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_16 = local_t2p_l13666_8bee33cb73_0.get()
                            _roots.operands[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                            _roots.operands[-1].append(value_18)
                            value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = local_t2p_l13666_8bee33cb73_0.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = local_t2p_l13667_87de3625ca_1.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            def value_25(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_electron_main_ts_t2p_static_fn_38_247858274e(state, capture0, capture1)
                                def clone():
                                    value_26 = capture0.get()
                                    value_27 = _Cell(value_26)
                                    value_28 = capture1.get()
                                    value_29 = value_28.clone() if value_28 is not None else None
                                    value_30 = _Cell(value_29)
                                    return value_25(value_27, value_30)
                                return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_38_247858274e, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_38_247858274e), (state, capture0, capture1,))
                            value_31 = _roots.keep(value_25(value_22, value_24))
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsWithIsolatedGlobal_1_ef59f419fd(state, value_20, value_32)
                            _roots.operands[-1].append(value_33)
                            raise _Return(value_33)
                    except _Thrown as value_15:
                        raise
                except BaseException as value_15:
                    value_14 = value_15
                if not isinstance(value_14, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_14):
                            with _roots.heap.statement_context:
                                value_34 = state.global_t2p_rt_electron_main_ts_active_3554____8fda046c2c.get()
                                _roots.operands[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _roots.operands[-1].append(value_35)
                                value_36 = _roots.keep(len(value_35.cells))
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                value_38 = value_37 > 0
                                if value_38:
                                    with _roots.heap.statement_context:
                                        value_39 = state.global_t2p_rt_electron_main_ts_active_3554____8fda046c2c.get()
                                        _roots.operands[-1].append(value_39)
                                        value_40 = state.global_t2p_rt_electron_main_ts_active_3554____8fda046c2c.get()
                                        _roots.operands[-1].append(value_40)
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _roots.operands[-1].append(value_41)
                                        value_42 = _roots.keep(len(value_41.cells))
                                        value_43 = int(value_42) & ((1 << 64) - 1)
                                        value_44 = value_43 - 1
                                        value_45 = int(value_44) & ((1 << 64) - 1)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_39.get()
                                        _roots.operands[-1].append(value_46)
                                        if value_45 < 0 or value_45 > len(value_46.cells):
                                            raise PortableFault(1, None)
                                        for value_47 in value_46.cells[value_45:]:
                                            value_47.clear()
                                        del value_46.cells[value_45:]
                                else:
                                    pass
                    except BaseException as value_15:
                        value_14 = value_15
                if value_14 is not None:
                    raise value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d = False
def fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, local_t2p_l13668_82c7a7ff7a_0):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d = True
    with state._heap.frame(state, (local_t2p_l13668_82c7a7ff7a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = state.global_t2p_rt_electron_main_ts_active_3554____8fda046c2c.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = _roots.keep(len(value_3.cells))
                value_5 = int(value_4) & ((1 << 64) - 1)
                value_6 = float(value_5)
                value_7 = value_6 == 0.0
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = _Cell("t2p: main native import requires its explicit active owner")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_8)
                        _roots.operands[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
                else:
                    pass
            try:
                value_10 = state.global_t2p_rt_electron_main_ts_active_3554____8fda046c2c.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = state.global_t2p_rt_electron_main_ts_active_3554____8fda046c2c.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 - 1.0
                value_18 = value_17
                if math.isnan(value_18):
                    value_18 = 0
                elif math.isinf(value_18):
                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                else:
                    value_18 = int(value_18)
                value_19 = int(value_18) & ((1 << 64) - 1)
                if value_19 < 0 or value_19 >= len(value_11.cells):
                    raise PortableFault(1, None)
                value_20 = value_11.cells[value_19].get()
                local_t2p_l13669_6c3a24c080_20 = _roots.bind(_Cell(value_20))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_22 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_23 = value_22 == "app"
                if value_23:
                    try:
                        value_24 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _roots.operands[0].append(value_27)
                        return value_27
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_29 = value_28 == "BrowserWindow"
                if value_29:
                    try:
                        value_30 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _roots.operands[0].append(value_33)
                        return value_33
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_35 = value_34 == "ipcMain"
                if value_35:
                    try:
                        value_36 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        value_38 = (value_37._fields[6].get() if value_37._addressed & (1 << 6) else value_37._fields[6])
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[0].append(value_41)
                        return value_41
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_42 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_43 = value_42 == "nativeTheme"
                if value_43:
                    with _roots.heap.statement_context:
                        value_44 = local_t2p_l13669_6c3a24c080_20.get()
                        _roots.operands[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = (value_45._fields[7].get() if value_45._addressed & (1 << 7) else value_45._fields[7])
                        _roots.operands[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                        value_49 = value_48 != "darwin"
                        if value_49:
                            with _roots.heap.statement_context:
                                value_50 = _Cell("t2p: nativeTheme requires its selected platform profile")
                                _roots.operands[-1].append(value_50)
                                value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_50)
                                _roots.operands[-1].append(value_51)
                                _roots.operands[0].append(value_51)
                                return value_51
                        else:
                            pass
                    try:
                        value_52 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        value_54 = (value_53._fields[20].get() if value_53._addressed & (1 << 20) else value_53._fields[20])
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                        _roots.operands[0].append(value_57)
                        return value_57
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_58 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_59 = value_58 == "nativeImage"
                value_60 = value_59
                if not value_59:
                    value_61 = local_t2p_l13668_82c7a7ff7a_0.get()
                    value_62 = value_61 == "Tray"
                    value_60 = value_62
                if value_60:
                    with _roots.heap.statement_context:
                        value_63 = local_t2p_l13669_6c3a24c080_20.get()
                        _roots.operands[-1].append(value_63)
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = (value_64._fields[7].get() if value_64._addressed & (1 << 7) else value_64._fields[7])
                        _roots.operands[-1].append(value_65)
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65.get()
                        _roots.operands[-1].append(value_66)
                        value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                        value_68 = value_67 != "darwin"
                        if value_68:
                            with _roots.heap.statement_context:
                                value_69 = _Cell("t2p: nativeImage/Tray need their selected Darwin profile")
                                _roots.operands[-1].append(value_69)
                                value_70 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_69)
                                _roots.operands[-1].append(value_70)
                                _roots.operands[0].append(value_70)
                                return value_70
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_71 = local_t2p_l13668_82c7a7ff7a_0.get()
                        value_72 = value_71 == "Tray"
                        if value_72:
                            value_74 = local_t2p_l13669_6c3a24c080_20.get()
                            _roots.operands[-1].append(value_74)
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            _roots.operands[-1].append(value_75)
                            value_76 = (value_75._fields[19].get() if value_75._addressed & (1 << 19) else value_75._fields[19])
                            _roots.operands[-1].append(value_76)
                            if value_76 is None:
                                raise PortableFault(1, None)
                            value_77 = value_76.get()
                            _roots.operands[-1].append(value_77)
                            value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                            _roots.operands[-1].append(value_78)
                            value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                            _roots.operands[-1].append(value_79)
                            value_73 = value_79
                        else:
                            value_80 = local_t2p_l13669_6c3a24c080_20.get()
                            _roots.operands[-1].append(value_80)
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            _roots.operands[-1].append(value_81)
                            value_82 = (value_81._fields[18].get() if value_81._addressed & (1 << 18) else value_81._fields[18])
                            _roots.operands[-1].append(value_82)
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            _roots.operands[-1].append(value_83)
                            value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                            _roots.operands[-1].append(value_84)
                            value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                            _roots.operands[-1].append(value_85)
                            value_73 = value_85
                        _roots.operands[0].append(value_73)
                        return value_73
                else:
                    pass
            with _roots.heap.statement_context:
                value_86 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_87 = value_86 == "powerMonitor"
                if value_87:
                    with _roots.heap.statement_context:
                        value_88 = local_t2p_l13669_6c3a24c080_20.get()
                        _roots.operands[-1].append(value_88)
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        _roots.operands[-1].append(value_89)
                        value_90 = (value_89._fields[7].get() if value_89._addressed & (1 << 7) else value_89._fields[7])
                        _roots.operands[-1].append(value_90)
                        if value_90 is None:
                            raise PortableFault(1, None)
                        value_91 = value_90.get()
                        _roots.operands[-1].append(value_91)
                        value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                        value_93 = value_92 != "darwin"
                        if value_93:
                            with _roots.heap.statement_context:
                                value_94 = _Cell("t2p: Electron powerMonitor needs its selected Darwin profile")
                                _roots.operands[-1].append(value_94)
                                value_95 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_94)
                                _roots.operands[-1].append(value_95)
                                _roots.operands[0].append(value_95)
                                return value_95
                        else:
                            pass
                    try:
                        value_96 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        value_98 = (value_97._fields[17].get() if value_97._addressed & (1 << 17) else value_97._fields[17])
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98.get()
                        value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
                        value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                        _roots.operands[0].append(value_101)
                        return value_101
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_102 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_103 = value_102 == "session"
                value_104 = value_103
                if not value_103:
                    value_105 = local_t2p_l13668_82c7a7ff7a_0.get()
                    value_106 = value_105 == "systemPreferences"
                    value_104 = value_106
                if value_104:
                    with _roots.heap.statement_context:
                        value_107 = local_t2p_l13669_6c3a24c080_20.get()
                        _roots.operands[-1].append(value_107)
                        if value_107 is None:
                            raise PortableFault(1, None)
                        value_108 = value_107.get()
                        _roots.operands[-1].append(value_108)
                        value_109 = (value_108._fields[7].get() if value_108._addressed & (1 << 7) else value_108._fields[7])
                        _roots.operands[-1].append(value_109)
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_110 = value_109.get()
                        _roots.operands[-1].append(value_110)
                        value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
                        value_112 = value_111 != "darwin"
                        if value_112:
                            with _roots.heap.statement_context:
                                value_113 = _Cell("t2p: Electron session bindings require their selected Darwin profile")
                                _roots.operands[-1].append(value_113)
                                value_114 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_113)
                                _roots.operands[-1].append(value_114)
                                _roots.operands[0].append(value_114)
                                return value_114
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_115 = local_t2p_l13668_82c7a7ff7a_0.get()
                        value_116 = value_115 == "session"
                        if value_116:
                            value_118 = local_t2p_l13669_6c3a24c080_20.get()
                            _roots.operands[-1].append(value_118)
                            if value_118 is None:
                                raise PortableFault(1, None)
                            value_119 = value_118.get()
                            _roots.operands[-1].append(value_119)
                            value_120 = (value_119._fields[12].get() if value_119._addressed & (1 << 12) else value_119._fields[12])
                            _roots.operands[-1].append(value_120)
                            if value_120 is None:
                                raise PortableFault(1, None)
                            value_121 = value_120.get()
                            _roots.operands[-1].append(value_121)
                            value_122 = (value_121._fields[0].get() if value_121._addressed & (1 << 0) else value_121._fields[0])
                            _roots.operands[-1].append(value_122)
                            value_123 = _storage._copy_37f69ecb266d05(value_122, False)
                            _roots.operands[-1].append(value_123)
                            value_117 = value_123
                        else:
                            value_124 = local_t2p_l13669_6c3a24c080_20.get()
                            _roots.operands[-1].append(value_124)
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124.get()
                            _roots.operands[-1].append(value_125)
                            value_126 = (value_125._fields[13].get() if value_125._addressed & (1 << 13) else value_125._fields[13])
                            _roots.operands[-1].append(value_126)
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126.get()
                            _roots.operands[-1].append(value_127)
                            value_128 = (value_127._fields[0].get() if value_127._addressed & (1 << 0) else value_127._fields[0])
                            _roots.operands[-1].append(value_128)
                            value_129 = _storage._copy_37f69ecb266d05(value_128, False)
                            _roots.operands[-1].append(value_129)
                            value_117 = value_129
                        _roots.operands[0].append(value_117)
                        return value_117
                else:
                    pass
            with _roots.heap.statement_context:
                value_130 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_131 = value_130 == "randomUUID"
                if value_131:
                    try:
                        value_132 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_132 is None:
                            raise PortableFault(1, None)
                        value_133 = value_132.get()
                        value_134 = (value_133._fields[15].get() if value_133._addressed & (1 << 15) else value_133._fields[15])
                        value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                        _roots.operands[0].append(value_135)
                        return value_135
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_136 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_137 = value_136 == "shell"
                if value_137:
                    with _roots.heap.statement_context:
                        value_138 = local_t2p_l13669_6c3a24c080_20.get()
                        _roots.operands[-1].append(value_138)
                        if value_138 is None:
                            raise PortableFault(1, None)
                        value_139 = value_138.get()
                        _roots.operands[-1].append(value_139)
                        value_140 = (value_139._fields[7].get() if value_139._addressed & (1 << 7) else value_139._fields[7])
                        _roots.operands[-1].append(value_140)
                        if value_140 is None:
                            raise PortableFault(1, None)
                        value_141 = value_140.get()
                        _roots.operands[-1].append(value_141)
                        value_142 = (value_141._fields[1].get() if value_141._addressed & (1 << 1) else value_141._fields[1])
                        value_143 = value_142 != "darwin"
                        if value_143:
                            with _roots.heap.statement_context:
                                value_144 = _Cell("t2p: Electron shell requires its selected Darwin profile")
                                _roots.operands[-1].append(value_144)
                                value_145 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_144)
                                _roots.operands[-1].append(value_145)
                                _roots.operands[0].append(value_145)
                                return value_145
                        else:
                            pass
                    try:
                        value_146 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_146 is None:
                            raise PortableFault(1, None)
                        value_147 = value_146.get()
                        value_148 = (value_147._fields[14].get() if value_147._addressed & (1 << 14) else value_147._fields[14])
                        if value_148 is None:
                            raise PortableFault(1, None)
                        value_149 = value_148.get()
                        value_150 = (value_149._fields[0].get() if value_149._addressed & (1 << 0) else value_149._fields[0])
                        value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                        _roots.operands[0].append(value_151)
                        return value_151
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_152 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_153 = value_152 == "protocol"
                if value_153:
                    with _roots.heap.statement_context:
                        value_154 = local_t2p_l13669_6c3a24c080_20.get()
                        _roots.operands[-1].append(value_154)
                        if value_154 is None:
                            raise PortableFault(1, None)
                        value_155 = value_154.get()
                        _roots.operands[-1].append(value_155)
                        value_156 = (value_155._fields[7].get() if value_155._addressed & (1 << 7) else value_155._fields[7])
                        _roots.operands[-1].append(value_156)
                        if value_156 is None:
                            raise PortableFault(1, None)
                        value_157 = value_156.get()
                        _roots.operands[-1].append(value_157)
                        value_158 = (value_157._fields[1].get() if value_157._addressed & (1 << 1) else value_157._fields[1])
                        value_159 = value_158 != "darwin"
                        if value_159:
                            with _roots.heap.statement_context:
                                value_160 = _Cell("t2p: Electron protocol requires its selected platform profile")
                                _roots.operands[-1].append(value_160)
                                value_161 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_160)
                                _roots.operands[-1].append(value_161)
                                _roots.operands[0].append(value_161)
                                return value_161
                        else:
                            pass
                    try:
                        value_162 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_162 is None:
                            raise PortableFault(1, None)
                        value_163 = value_162.get()
                        value_164 = (value_163._fields[11].get() if value_163._addressed & (1 << 11) else value_163._fields[11])
                        if value_164 is None:
                            raise PortableFault(1, None)
                        value_165 = value_164.get()
                        value_166 = (value_165._fields[0].get() if value_165._addressed & (1 << 0) else value_165._fields[0])
                        value_167 = _storage._copy_37f69ecb266d05(value_166, False)
                        _roots.operands[0].append(value_167)
                        return value_167
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_168 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_169 = value_168 == "dialog"
                if value_169:
                    try:
                        value_170 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_170 is None:
                            raise PortableFault(1, None)
                        value_171 = value_170.get()
                        value_172 = (value_171._fields[10].get() if value_171._addressed & (1 << 10) else value_171._fields[10])
                        if value_172 is None:
                            raise PortableFault(1, None)
                        value_173 = value_172.get()
                        value_174 = (value_173._fields[0].get() if value_173._addressed & (1 << 0) else value_173._fields[0])
                        value_175 = _storage._copy_37f69ecb266d05(value_174, False)
                        _roots.operands[0].append(value_175)
                        return value_175
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_176 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_177 = value_176 == "Menu"
                value_178 = value_177
                if not value_177:
                    value_179 = local_t2p_l13668_82c7a7ff7a_0.get()
                    value_180 = value_179 == "MenuItem"
                    value_178 = value_180
                if value_178:
                    with _roots.heap.statement_context:
                        value_181 = local_t2p_l13669_6c3a24c080_20.get()
                        _roots.operands[-1].append(value_181)
                        if value_181 is None:
                            raise PortableFault(1, None)
                        value_182 = value_181.get()
                        _roots.operands[-1].append(value_182)
                        value_183 = (value_182._fields[7].get() if value_182._addressed & (1 << 7) else value_182._fields[7])
                        _roots.operands[-1].append(value_183)
                        if value_183 is None:
                            raise PortableFault(1, None)
                        value_184 = value_183.get()
                        _roots.operands[-1].append(value_184)
                        value_185 = (value_184._fields[1].get() if value_184._addressed & (1 << 1) else value_184._fields[1])
                        value_186 = value_185 != "darwin"
                        if value_186:
                            with _roots.heap.statement_context:
                                value_187 = _Cell("t2p: Electron Menu needs its selected Darwin profile")
                                _roots.operands[-1].append(value_187)
                                value_188 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_187)
                                _roots.operands[-1].append(value_188)
                                _roots.operands[0].append(value_188)
                                return value_188
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_189 = local_t2p_l13668_82c7a7ff7a_0.get()
                        value_190 = value_189 == "Menu"
                        if value_190:
                            value_192 = local_t2p_l13669_6c3a24c080_20.get()
                            _roots.operands[-1].append(value_192)
                            if value_192 is None:
                                raise PortableFault(1, None)
                            value_193 = value_192.get()
                            _roots.operands[-1].append(value_193)
                            value_194 = (value_193._fields[16].get() if value_193._addressed & (1 << 16) else value_193._fields[16])
                            _roots.operands[-1].append(value_194)
                            if value_194 is None:
                                raise PortableFault(1, None)
                            value_195 = value_194.get()
                            _roots.operands[-1].append(value_195)
                            value_196 = (value_195._fields[1].get() if value_195._addressed & (1 << 1) else value_195._fields[1])
                            _roots.operands[-1].append(value_196)
                            value_197 = _storage._copy_37f69ecb266d05(value_196, False)
                            _roots.operands[-1].append(value_197)
                            value_191 = value_197
                        else:
                            value_198 = local_t2p_l13669_6c3a24c080_20.get()
                            _roots.operands[-1].append(value_198)
                            if value_198 is None:
                                raise PortableFault(1, None)
                            value_199 = value_198.get()
                            _roots.operands[-1].append(value_199)
                            value_200 = (value_199._fields[16].get() if value_199._addressed & (1 << 16) else value_199._fields[16])
                            _roots.operands[-1].append(value_200)
                            if value_200 is None:
                                raise PortableFault(1, None)
                            value_201 = value_200.get()
                            _roots.operands[-1].append(value_201)
                            value_202 = (value_201._fields[2].get() if value_201._addressed & (1 << 2) else value_201._fields[2])
                            _roots.operands[-1].append(value_202)
                            value_203 = _storage._copy_37f69ecb266d05(value_202, False)
                            _roots.operands[-1].append(value_203)
                            value_191 = value_203
                        _roots.operands[0].append(value_191)
                        return value_191
                else:
                    pass
            with _roots.heap.statement_context:
                value_204 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_205 = value_204 == "clipboard"
                if value_205:
                    with _roots.heap.statement_context:
                        value_206 = local_t2p_l13669_6c3a24c080_20.get()
                        _roots.operands[-1].append(value_206)
                        if value_206 is None:
                            raise PortableFault(1, None)
                        value_207 = value_206.get()
                        _roots.operands[-1].append(value_207)
                        value_208 = (value_207._fields[7].get() if value_207._addressed & (1 << 7) else value_207._fields[7])
                        _roots.operands[-1].append(value_208)
                        if value_208 is None:
                            raise PortableFault(1, None)
                        value_209 = value_208.get()
                        _roots.operands[-1].append(value_209)
                        value_210 = (value_209._fields[1].get() if value_209._addressed & (1 << 1) else value_209._fields[1])
                        value_211 = value_210 != "darwin"
                        if value_211:
                            with _roots.heap.statement_context:
                                value_212 = _Cell("t2p: Electron clipboard needs its selected platform profile")
                                _roots.operands[-1].append(value_212)
                                value_213 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_212)
                                _roots.operands[-1].append(value_213)
                                _roots.operands[0].append(value_213)
                                return value_213
                        else:
                            pass
                    try:
                        value_214 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_214 is None:
                            raise PortableFault(1, None)
                        value_215 = value_214.get()
                        value_216 = (value_215._fields[9].get() if value_215._addressed & (1 << 9) else value_215._fields[9])
                        if value_216 is None:
                            raise PortableFault(1, None)
                        value_217 = value_216.get()
                        value_218 = (value_217._fields[0].get() if value_217._addressed & (1 << 0) else value_217._fields[0])
                        value_219 = _storage._copy_37f69ecb266d05(value_218, False)
                        _roots.operands[0].append(value_219)
                        return value_219
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_220 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_221 = value_220 == "process"
                if value_221:
                    try:
                        value_222 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_222 is None:
                            raise PortableFault(1, None)
                        value_223 = value_222.get()
                        value_224 = (value_223._fields[3].get() if value_223._addressed & (1 << 3) else value_223._fields[3])
                        value_225 = _storage._copy_37f69ecb266d05(value_224, False)
                        _roots.operands[0].append(value_225)
                        return value_225
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_226 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_227 = value_226 == "join"
                if value_227:
                    try:
                        value_228 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_228 is None:
                            raise PortableFault(1, None)
                        value_229 = value_228.get()
                        value_230 = (value_229._fields[4].get() if value_229._addressed & (1 << 4) else value_229._fields[4])
                        if value_230 is None:
                            raise PortableFault(1, None)
                        value_231 = value_230.get()
                        value_232 = (value_231._fields[1].get() if value_231._addressed & (1 << 1) else value_231._fields[1])
                        value_233 = _storage._copy_37f69ecb266d05(value_232, False)
                        _roots.operands[0].append(value_233)
                        return value_233
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_234 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_235 = value_234 == "resolve"
                if value_235:
                    try:
                        value_236 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_236 is None:
                            raise PortableFault(1, None)
                        value_237 = value_236.get()
                        value_238 = (value_237._fields[4].get() if value_237._addressed & (1 << 4) else value_237._fields[4])
                        if value_238 is None:
                            raise PortableFault(1, None)
                        value_239 = value_238.get()
                        value_240 = (value_239._fields[2].get() if value_239._addressed & (1 << 2) else value_239._fields[2])
                        value_241 = _storage._copy_37f69ecb266d05(value_240, False)
                        _roots.operands[0].append(value_241)
                        return value_241
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_242 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_243 = value_242 == "extname"
                if value_243:
                    try:
                        value_244 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_244 is None:
                            raise PortableFault(1, None)
                        value_245 = value_244.get()
                        value_246 = (value_245._fields[4].get() if value_245._addressed & (1 << 4) else value_245._fields[4])
                        if value_246 is None:
                            raise PortableFault(1, None)
                        value_247 = value_246.get()
                        value_248 = (value_247._fields[3].get() if value_247._addressed & (1 << 3) else value_247._fields[3])
                        value_249 = _storage._copy_37f69ecb266d05(value_248, False)
                        _roots.operands[0].append(value_249)
                        return value_249
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_250 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_251 = value_250 == "sep"
                if value_251:
                    try:
                        value_252 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_252 is None:
                            raise PortableFault(1, None)
                        value_253 = value_252.get()
                        value_254 = (value_253._fields[4].get() if value_253._addressed & (1 << 4) else value_253._fields[4])
                        if value_254 is None:
                            raise PortableFault(1, None)
                        value_255 = value_254.get()
                        value_256 = (value_255._fields[4].get() if value_255._addressed & (1 << 4) else value_255._fields[4])
                        value_257 = _storage._copy_37f69ecb266d05(value_256, False)
                        _roots.operands[0].append(value_257)
                        return value_257
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_258 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_259 = value_258 == "fileURLToPath"
                if value_259:
                    try:
                        value_260 = local_t2p_l13669_6c3a24c080_20.get()
                        if value_260 is None:
                            raise PortableFault(1, None)
                        value_261 = value_260.get()
                        value_262 = (value_261._fields[4].get() if value_261._addressed & (1 << 4) else value_261._fields[4])
                        if value_262 is None:
                            raise PortableFault(1, None)
                        value_263 = value_262.get()
                        value_264 = (value_263._fields[5].get() if value_263._addressed & (1 << 5) else value_263._fields[5])
                        value_265 = _storage._copy_37f69ecb266d05(value_264, False)
                        _roots.operands[0].append(value_265)
                        return value_265
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_266 = local_t2p_l13668_82c7a7ff7a_0.get()
                value_267 = "t2p: main native binding is not admitted: " + value_266
                value_268 = _Cell(value_267)
                _roots.operands[-1].append(value_268)
                value_269 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_268)
                _roots.operands[-1].append(value_269)
                _roots.operands[0].append(value_269)
                return value_269
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_text_6256____02a787bac8 = False
def fn_t2p_rt_electron_main_ts_text_6256____02a787bac8(state, local_t2p_l13670_2a4c7f4d8d_0, local_t2p_l13671_1d655d690a_1) -> str:
    "Generated function: fn_t2p_rt_electron_main_ts_text_6256____02a787bac8"
    global _linked_fn_t2p_rt_electron_main_ts_text_6256____02a787bac8, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_main_ts_text_6256____02a787bac8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_main_ts_text_6256____02a787bac8 = True
    with state._heap.frame(state, (local_t2p_l13670_2a4c7f4d8d_0, local_t2p_l13671_1d655d690a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13670_2a4c7f4d8d_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                if value_5:
                    try:
                        value_6 = local_t2p_l13670_2a4c7f4d8d_0.get()
                        if value_6.tag != 4:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        return value_7
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l13671_1d655d690a_1.get()
                value_9 = "t2p: native main " + value_8
                value_10 = value_9 + " requires its original string protocol"
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_11)
                _roots.operands[-1].append(value_12)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_windowValue_6437_d76fab5bf3 = False
def fn_t2p_rt_electron_main_ts_windowValue_6437_d76fab5bf3(state, local_t2p_l13672_39e776d0c3_0, local_t2p_l13673_a1f80fd1c1_1, local_t2p_l13674_d0a5d8ca50_2):
    "Generated function: fn_t2p_rt_electron_main_ts_windowValue_6437_d76fab5bf3"
    global _linked_fn_t2p_rt_electron_main_ts_windowValue_6437_d76fab5bf3, unit_232313f05355, unit_51fda80c043a, unit_583df7cec974, unit_73e301235121, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c790a5ee1f15, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_main_ts_windowValue_6437_d76fab5bf3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_main_ts_windowValue_6437_d76fab5bf3 = True
    with state._heap.frame(state, (local_t2p_l13672_39e776d0c3_0, local_t2p_l13673_a1f80fd1c1_1, local_t2p_l13674_d0a5d8ca50_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[23].get() if value_5._addressed & (1 << 23) else value_5._fields[23])
                value_7 = _roots.keep(not (value_6))
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = _Cell("t2p: Electron main owner is retired")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_8)
                        _roots.operands[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                value_12 = (value_11._fields[22].get() if value_11._addressed & (1 << 22) else value_11._fields[22])
                _roots.operands[-1].append(value_12)
                value_13 = _storage._read_tag_d3a5a68f08cd9b(value_12, _roots.operands[-1])
                value_14 = value_13 == 1
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l13672_39e776d0c3_0.get()
                        _roots.operands[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = (value_16._fields[22].get() if value_16._addressed & (1 << 22) else value_16._fields[22])
                        _roots.operands[-1].append(value_17)
                        if value_17.tag != 1:
                            raise PortableFault(1, None)
                        value_18 = value_17._read(0)
                        _roots.operands[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                        _roots.operands[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                        _roots.operands[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.invoke()
                        local_t2p_l13675_8e60f0c2b8_23 = value_23
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l13672_39e776d0c3_0.get()
                        _roots.operands[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = (value_26._fields[23].get() if value_26._addressed & (1 << 23) else value_26._fields[23])
                        value_28 = _roots.keep(not (value_27))
                        if value_28:
                            with _roots.heap.statement_context:
                                value_29 = _Cell("t2p: Electron main owner retired during its readiness check")
                                _roots.operands[-1].append(value_29)
                                value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_29)
                                _roots.operands[-1].append(value_30)
                                _roots.operands[0].append(value_30)
                                return value_30
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_31 = local_t2p_l13675_8e60f0c2b8_23
                        value_32 = _roots.keep(not (value_31))
                        if value_32:
                            with _roots.heap.statement_context:
                                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell("Cannot create BrowserWindow before app is ready")
                                _roots.operands[-1].append(value_35)
                                value_36 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_34, value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_37)
                                _roots.operands[-1].append(value_38)
                                _roots.operands[0].append(value_38)
                                return value_38
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_39 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _roots.operands[-1].append(value_40)
                value_41 = (value_40._fields[7].get() if value_40._addressed & (1 << 7) else value_40._fields[7])
                _roots.operands[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _roots.operands[-1].append(value_42)
                value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l13673_a1f80fd1c1_1.get()
                _roots.operands[-1].append(value_44)
                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                _roots.operands[-1].append(value_45)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_46 = value_43.invoke(value_45)
                _roots.operands[-1].append(value_46)
                local_t2p_l13676_1d8c2604cc_46 = _roots.bind(_Cell(value_46))
            with _roots.heap.statement_context:
                value_48 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _roots.operands[-1].append(value_49)
                value_50 = (value_49._fields[23].get() if value_49._addressed & (1 << 23) else value_49._fields[23])
                value_51 = _roots.keep(not (value_50))
                if value_51:
                    with _roots.heap.statement_context:
                        value_52 = local_t2p_l13672_39e776d0c3_0.get()
                        _roots.operands[-1].append(value_52)
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _roots.operands[-1].append(value_53)
                        value_54 = (value_53._fields[7].get() if value_53._addressed & (1 << 7) else value_53._fields[7])
                        _roots.operands[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = (value_55._fields[6].get() if value_55._addressed & (1 << 6) else value_55._fields[6])
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l13676_1d8c2604cc_46.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                        _roots.operands[-1].append(value_58)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_59 = value_56.invoke(value_58)
                        value_60 = _roots.keep(not (value_59))
                        if value_60:
                            with _roots.heap.statement_context:
                                value_61 = local_t2p_l13672_39e776d0c3_0.get()
                                _roots.operands[-1].append(value_61)
                                if value_61 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_61.get()
                                _roots.operands[-1].append(value_62)
                                value_63 = (value_62._fields[7].get() if value_62._addressed & (1 << 7) else value_62._fields[7])
                                _roots.operands[-1].append(value_63)
                                if value_63 is None:
                                    raise PortableFault(1, None)
                                value_64 = value_63.get()
                                _roots.operands[-1].append(value_64)
                                value_65 = (value_64._fields[5].get() if value_64._addressed & (1 << 5) else value_64._fields[5])
                                _roots.operands[-1].append(value_65)
                                value_66 = local_t2p_l13676_1d8c2604cc_46.get()
                                _roots.operands[-1].append(value_66)
                                value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                _roots.operands[-1].append(value_67)
                                if value_65 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_65.invoke(value_67)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_69 = _Cell("t2p: Electron main retired during window creation")
                        _roots.operands[-1].append(value_69)
                        value_70 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_69)
                        _roots.operands[-1].append(value_70)
                        _roots.operands[0].append(value_70)
                        return value_70
                else:
                    pass
            with _roots.heap.statement_context:
                value_71 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_71)
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                _roots.operands[-1].append(value_72)
                value_73 = (value_72._fields[22].get() if value_72._addressed & (1 << 22) else value_72._fields[22])
                _roots.operands[-1].append(value_73)
                value_74 = _storage._copy_d3a5a68f08cd9b(value_73, False)
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = local_t2p_l13674_d0a5d8ca50_2.get()
                _roots.operands[-1].append(value_76)
                value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_24bb544553(state, value_75, value_78)
                _roots.operands[-1].append(value_79)
                local_t2p_l13677_2e1250e72f_79 = _roots.bind(_Cell(value_79))
            with _roots.heap.statement_context:
                value_81 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_82)
                _roots.operands[-1].append(value_83)
                value_84 = _Cell(value_83)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell("WebContents")
                _roots.operands[-1].append(value_85)
                with _roots.heap.scope_context:
                    try:
                        value_86 = [_Cell(item) for item in ("mainFrame", "setWindowOpenHandler", "on", "send",)]
                        value_87 = _Vector(value_86, 4)
                        local_t2p_l13678_29f94f1f7f_87 = _roots.bind(_Cell(value_87))
                    finally:
                        _roots.heap.poll()
                    value_89 = _roots.keep(local_t2p_l13678_29f94f1f7f_87)
                    value_90 = _roots.keep(value_89)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = _Cell(False)
                _roots.operands[-1].append(value_92)
                value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_84, value_85, value_91, value_92)
                _roots.operands[-1].append(value_93)
                local_t2p_l13679_ac64fe8e3c_93 = _roots.bind(_Cell(value_93))
            with _roots.heap.statement_context:
                value_95 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_96)
                _roots.operands[-1].append(value_97)
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = _Cell("WebFrameMain")
                _roots.operands[-1].append(value_99)
                with _roots.heap.scope_context:
                    try:
                        value_100 = _Vector([], 0)
                        local_t2p_l13680_69496b7f82_100 = _roots.bind(_Cell(value_100))
                    finally:
                        _roots.heap.poll()
                    value_102 = _roots.keep(local_t2p_l13680_69496b7f82_100)
                    value_103 = _roots.keep(value_102)
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                value_105 = _Cell(False)
                _roots.operands[-1].append(value_105)
                value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_98, value_99, value_104, value_105)
                _roots.operands[-1].append(value_106)
                local_t2p_l13681_1c8682cdea_106 = _roots.bind(_Cell(value_106))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_108 = local_t2p_l13677_2e1250e72f_79.get()
                        _roots.operands[-1].append(value_108)
                        value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                        _roots.operands[-1].append(value_109)
                        value_110 = local_t2p_l13676_1d8c2604cc_46.get()
                        _roots.operands[-1].append(value_110)
                        value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                        _roots.operands[-1].append(value_111)
                        value_112 = local_t2p_l13679_ac64fe8e3c_93.get()
                        _roots.operands[-1].append(value_112)
                        value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                        _roots.operands[-1].append(value_113)
                        value_114 = local_t2p_l13681_1c8682cdea_106.get()
                        _roots.operands[-1].append(value_114)
                        value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = _Vector([], 0)
                                local_t2p_l13682_83fdcc6e86_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l13682_83fdcc6e86_116)
                            value_119 = _roots.keep(value_118)
                        with _roots.heap.scope_context:
                            try:
                                value_120 = _Vector([], 0)
                                local_t2p_l13683_819d792b32_120 = _roots.bind(_Cell(value_120))
                            finally:
                                _roots.heap.poll()
                            value_122 = _roots.keep(local_t2p_l13683_819d792b32_120)
                            value_123 = _roots.keep(value_122)
                        value_124 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_124)
                        with _roots.heap.scope_context:
                            try:
                                value_125 = _Vector([], 0)
                                local_t2p_l13684_77d8224035_125 = _roots.bind(_Cell(value_125))
                            finally:
                                _roots.heap.poll()
                            value_127 = _roots.keep(local_t2p_l13684_77d8224035_125)
                            value_128 = _roots.keep(value_127)
                        value_129 = _roots.keep(Type_t2p_rt_electron_main_ts_JsMainWindow_282_e62fa4d878(value_109, value_111, value_113, value_115, False, value_119, value_123, value_124, value_128))
                        local_t2p_l13685_b5bd68cee5_129 = _roots.bind(_Cell(value_129))
                    value_131 = _roots.keep(local_t2p_l13685_b5bd68cee5_129)
                    value_132 = _roots.keep(value_131)
                local_t2p_l13686_92f5add161_132 = _roots.bind(_Cell(value_132))
            with _roots.heap.statement_context:
                value_134 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_134)
                if value_134 is None:
                    raise PortableFault(1, None)
                value_135 = value_134.get()
                _roots.operands[-1].append(value_135)
                value_136 = (value_135._fields[8].get() if value_135._addressed & (1 << 8) else value_135._fields[8])
                _roots.operands[-1].append(value_136)
                if value_136 is None:
                    raise PortableFault(1, None)
                value_137 = value_136.get()
                _roots.operands[-1].append(value_137)
                value_138 = local_t2p_l13686_92f5add161_132.get()
                _roots.operands[-1].append(value_138)
                value_139 = _roots.keep(value_137.capacity)
                try:
                    value_137.cells.append(_Cell(value_138))
                    value_140 = _roots.keep(len(value_137.cells))
                    value_137.capacity = value_139 if value_140 <= value_139 else max(value_140, max(1, value_139 * 2))
                    if value_137.capacity != value_139:
                        value_137.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_141 = local_t2p_l13677_2e1250e72f_79.get()
                _roots.operands[-1].append(value_141)
                value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                _roots.operands[-1].append(value_142)
                value_143 = _Cell(value_142)
                _roots.operands[-1].append(value_143)
                value_144 = _Cell("webContents")
                _roots.operands[-1].append(value_144)
                value_145 = local_t2p_l13679_ac64fe8e3c_93.get()
                _roots.operands[-1].append(value_145)
                value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                _roots.operands[-1].append(value_146)
                value_147 = _Cell(value_146)
                _roots.operands[-1].append(value_147)
                value_148 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_143, value_144, value_147)
            with _roots.heap.statement_context:
                value_149 = local_t2p_l13679_ac64fe8e3c_93.get()
                _roots.operands[-1].append(value_149)
                value_150 = _storage._copy_37f69ecb266d05(value_149, False)
                _roots.operands[-1].append(value_150)
                value_151 = _Cell(value_150)
                _roots.operands[-1].append(value_151)
                value_152 = _Cell("mainFrame")
                _roots.operands[-1].append(value_152)
                value_153 = local_t2p_l13681_1c8682cdea_106.get()
                _roots.operands[-1].append(value_153)
                value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                _roots.operands[-1].append(value_154)
                value_155 = _Cell(value_154)
                _roots.operands[-1].append(value_155)
                value_156 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_151, value_152, value_155)
            with _roots.heap.statement_context:
                value_157 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_157)
                if value_157 is None:
                    raise PortableFault(1, None)
                value_158 = value_157.get()
                _roots.operands[-1].append(value_158)
                value_159 = (value_158._fields[22].get() if value_158._addressed & (1 << 22) else value_158._fields[22])
                _roots.operands[-1].append(value_159)
                value_160 = _storage._copy_d3a5a68f08cd9b(value_159, False)
                _roots.operands[-1].append(value_160)
                value_161 = _Cell(value_160)
                _roots.operands[-1].append(value_161)
                value_162 = local_t2p_l13677_2e1250e72f_79.get()
                _roots.operands[-1].append(value_162)
                value_163 = _storage._copy_37f69ecb266d05(value_162, False)
                _roots.operands[-1].append(value_163)
                value_164 = _Cell(value_163)
                _roots.operands[-1].append(value_164)
                value_165 = local_t2p_l13676_1d8c2604cc_46.get()
                _roots.operands[-1].append(value_165)
                value_166 = _storage._copy_37f69ecb266d05(value_165, False)
                _roots.operands[-1].append(value_166)
                value_167 = _Cell(value_166)
                _roots.operands[-1].append(value_167)
                value_168 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_168)
                value_169 = _Cell(value_168)
                _roots.operands[-1].append(value_169)
                value_170 = local_t2p_l13676_1d8c2604cc_46.get()
                _roots.operands[-1].append(value_170)
                value_171 = _storage._copy_37f69ecb266d05(value_170, False)
                _roots.operands[-1].append(value_171)
                value_172 = _Cell(value_171)
                _roots.operands[-1].append(value_172)
                value_173 = local_t2p_l13686_92f5add161_132.get()
                _roots.operands[-1].append(value_173)
                value_174 = _Cell(value_173)
                _roots.operands[-1].append(value_174)
                def value_175(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_76_56ee637fe9(state, capture0, capture1, capture2)
                    def clone():
                        value_176 = capture0.get()
                        value_177 = _Cell(value_176)
                        value_178 = capture1.get()
                        value_179 = _storage._copy_37f69ecb266d05(value_178, True)
                        value_180 = _Cell(value_179)
                        value_181 = capture2.get()
                        value_182 = _Cell(value_181)
                        return value_175(value_177, value_180, value_182)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_76_56ee637fe9, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_76_56ee637fe9), (state, capture0, capture1, capture2,))
                value_183 = _roots.keep(value_175(value_169, value_172, value_174))
                value_184 = _Cell(value_183)
                _roots.operands[-1].append(value_184)
                value_185 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_17bb124003(state, value_161, value_164, value_167, value_184)
            with _roots.heap.statement_context:
                value_186 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_186)
                if value_186 is None:
                    raise PortableFault(1, None)
                value_187 = value_186.get()
                _roots.operands[-1].append(value_187)
                value_188 = (value_187._fields[22].get() if value_187._addressed & (1 << 22) else value_187._fields[22])
                _roots.operands[-1].append(value_188)
                value_189 = _storage._read_tag_d3a5a68f08cd9b(value_188, _roots.operands[-1])
                value_190 = value_189 == 0
                if value_190:
                    with _roots.heap.statement_context:
                        value_191 = local_t2p_l13677_2e1250e72f_79.get()
                        _roots.operands[-1].append(value_191)
                        value_192 = _storage._copy_37f69ecb266d05(value_191, False)
                        _roots.operands[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _roots.operands[-1].append(value_193)
                        value_194 = _Cell("once")
                        _roots.operands[-1].append(value_194)
                        value_195 = _Cell("once")
                        _roots.operands[-1].append(value_195)
                        value_196 = local_t2p_l13677_2e1250e72f_79.get()
                        _roots.operands[-1].append(value_196)
                        value_197 = _storage._copy_37f69ecb266d05(value_196, False)
                        _roots.operands[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _roots.operands[-1].append(value_198)
                        value_199 = local_t2p_l13686_92f5add161_132.get()
                        _roots.operands[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        def value_201(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_t2p_rt_electron_main_ts_t2p_static_fn_77_0ea3e971e3(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_202 = capture0.get()
                                value_203 = _storage._copy_37f69ecb266d05(value_202, True)
                                value_204 = _Cell(value_203)
                                value_205 = capture1.get()
                                value_206 = _Cell(value_205)
                                return value_201(value_204, value_206)
                            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_77_0ea3e971e3, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_77_0ea3e971e3), (state, capture0, capture1,))
                        value_207 = _roots.keep(value_201(value_198, value_200))
                        value_208 = _Cell(value_207)
                        _roots.operands[-1].append(value_208)
                        value_209 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_195, value_208)
                        _roots.operands[-1].append(value_209)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        value_211 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_193, value_194, value_210)
                else:
                    pass
            with _roots.heap.statement_context:
                value_212 = local_t2p_l13677_2e1250e72f_79.get()
                _roots.operands[-1].append(value_212)
                value_213 = _storage._copy_37f69ecb266d05(value_212, False)
                _roots.operands[-1].append(value_213)
                value_214 = _Cell(value_213)
                _roots.operands[-1].append(value_214)
                value_215 = _Cell("loadFile")
                _roots.operands[-1].append(value_215)
                value_216 = _Cell("loadFile")
                _roots.operands[-1].append(value_216)
                value_217 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_217)
                value_218 = _Cell(value_217)
                _roots.operands[-1].append(value_218)
                value_219 = local_t2p_l13676_1d8c2604cc_46.get()
                _roots.operands[-1].append(value_219)
                value_220 = _storage._copy_37f69ecb266d05(value_219, False)
                _roots.operands[-1].append(value_220)
                value_221 = _Cell(value_220)
                _roots.operands[-1].append(value_221)
                value_222 = local_t2p_l13677_2e1250e72f_79.get()
                _roots.operands[-1].append(value_222)
                value_223 = _storage._copy_37f69ecb266d05(value_222, False)
                _roots.operands[-1].append(value_223)
                value_224 = _Cell(value_223)
                _roots.operands[-1].append(value_224)
                def value_225(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_80_481466b6db(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_226 = capture0.get()
                        value_227 = _Cell(value_226)
                        value_228 = capture1.get()
                        value_229 = _storage._copy_37f69ecb266d05(value_228, True)
                        value_230 = _Cell(value_229)
                        value_231 = capture2.get()
                        value_232 = _storage._copy_37f69ecb266d05(value_231, True)
                        value_233 = _Cell(value_232)
                        return value_225(value_227, value_230, value_233)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_80_481466b6db, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_80_481466b6db), (state, capture0, capture1, capture2,))
                value_234 = _roots.keep(value_225(value_218, value_221, value_224))
                value_235 = _Cell(value_234)
                _roots.operands[-1].append(value_235)
                value_236 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_216, value_235)
                _roots.operands[-1].append(value_236)
                value_237 = _Cell(value_236)
                _roots.operands[-1].append(value_237)
                value_238 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_214, value_215, value_237)
            with _roots.heap.statement_context:
                value_239 = local_t2p_l13677_2e1250e72f_79.get()
                _roots.operands[-1].append(value_239)
                value_240 = _storage._copy_37f69ecb266d05(value_239, False)
                _roots.operands[-1].append(value_240)
                value_241 = _Cell(value_240)
                _roots.operands[-1].append(value_241)
                value_242 = _Cell("show")
                _roots.operands[-1].append(value_242)
                value_243 = _Cell("show")
                _roots.operands[-1].append(value_243)
                value_244 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_244)
                value_245 = _Cell(value_244)
                _roots.operands[-1].append(value_245)
                value_246 = local_t2p_l13676_1d8c2604cc_46.get()
                _roots.operands[-1].append(value_246)
                value_247 = _storage._copy_37f69ecb266d05(value_246, False)
                _roots.operands[-1].append(value_247)
                value_248 = _Cell(value_247)
                _roots.operands[-1].append(value_248)
                def value_249(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_83_25b695684d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_250 = capture0.get()
                        value_251 = _Cell(value_250)
                        value_252 = capture1.get()
                        value_253 = _storage._copy_37f69ecb266d05(value_252, True)
                        value_254 = _Cell(value_253)
                        return value_249(value_251, value_254)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_83_25b695684d, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_83_25b695684d), (state, capture0, capture1,))
                value_255 = _roots.keep(value_249(value_245, value_248))
                value_256 = _Cell(value_255)
                _roots.operands[-1].append(value_256)
                value_257 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_243, value_256)
                _roots.operands[-1].append(value_257)
                value_258 = _Cell(value_257)
                _roots.operands[-1].append(value_258)
                value_259 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_241, value_242, value_258)
            with _roots.heap.statement_context:
                value_260 = local_t2p_l13677_2e1250e72f_79.get()
                _roots.operands[-1].append(value_260)
                value_261 = _storage._copy_37f69ecb266d05(value_260, False)
                _roots.operands[-1].append(value_261)
                value_262 = _Cell(value_261)
                _roots.operands[-1].append(value_262)
                value_263 = _Cell("destroy")
                _roots.operands[-1].append(value_263)
                value_264 = _Cell("destroy")
                _roots.operands[-1].append(value_264)
                value_265 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_265)
                value_266 = _Cell(value_265)
                _roots.operands[-1].append(value_266)
                value_267 = local_t2p_l13676_1d8c2604cc_46.get()
                _roots.operands[-1].append(value_267)
                value_268 = _storage._copy_37f69ecb266d05(value_267, False)
                _roots.operands[-1].append(value_268)
                value_269 = _Cell(value_268)
                _roots.operands[-1].append(value_269)
                def value_270(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_84_f518a78a00(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_271 = capture0.get()
                        value_272 = _Cell(value_271)
                        value_273 = capture1.get()
                        value_274 = _storage._copy_37f69ecb266d05(value_273, True)
                        value_275 = _Cell(value_274)
                        return value_270(value_272, value_275)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_84_f518a78a00, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_84_f518a78a00), (state, capture0, capture1,))
                value_276 = _roots.keep(value_270(value_266, value_269))
                value_277 = _Cell(value_276)
                _roots.operands[-1].append(value_277)
                value_278 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_264, value_277)
                _roots.operands[-1].append(value_278)
                value_279 = _Cell(value_278)
                _roots.operands[-1].append(value_279)
                value_280 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_262, value_263, value_279)
            with _roots.heap.statement_context:
                value_281 = local_t2p_l13672_39e776d0c3_0.get()
                _roots.operands[-1].append(value_281)
                if value_281 is None:
                    raise PortableFault(1, None)
                value_282 = value_281.get()
                _roots.operands[-1].append(value_282)
                value_283 = (value_282._fields[22].get() if value_282._addressed & (1 << 22) else value_282._fields[22])
                _roots.operands[-1].append(value_283)
                value_284 = _storage._read_tag_d3a5a68f08cd9b(value_283, _roots.operands[-1])
                value_285 = value_284 == 0
                if value_285:
                    with _roots.heap.statement_context:
                        value_286 = local_t2p_l13677_2e1250e72f_79.get()
                        _roots.operands[-1].append(value_286)
                        value_287 = _storage._copy_37f69ecb266d05(value_286, False)
                        _roots.operands[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _roots.operands[-1].append(value_288)
                        value_289 = _Cell("isDestroyed")
                        _roots.operands[-1].append(value_289)
                        value_290 = _Cell("isDestroyed")
                        _roots.operands[-1].append(value_290)
                        value_291 = local_t2p_l13672_39e776d0c3_0.get()
                        _roots.operands[-1].append(value_291)
                        value_292 = _Cell(value_291)
                        _roots.operands[-1].append(value_292)
                        value_293 = local_t2p_l13676_1d8c2604cc_46.get()
                        _roots.operands[-1].append(value_293)
                        value_294 = _storage._copy_37f69ecb266d05(value_293, False)
                        _roots.operands[-1].append(value_294)
                        value_295 = _Cell(value_294)
                        _roots.operands[-1].append(value_295)
                        value_296 = local_t2p_l13686_92f5add161_132.get()
                        _roots.operands[-1].append(value_296)
                        value_297 = _Cell(value_296)
                        _roots.operands[-1].append(value_297)
                        def value_298(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return fn_t2p_rt_electron_main_ts_t2p_static_fn_86_510e226e1c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_299 = capture0.get()
                                value_300 = _Cell(value_299)
                                value_301 = capture1.get()
                                value_302 = _storage._copy_37f69ecb266d05(value_301, True)
                                value_303 = _Cell(value_302)
                                value_304 = capture2.get()
                                value_305 = _Cell(value_304)
                                return value_298(value_300, value_303, value_305)
                            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_86_510e226e1c, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_86_510e226e1c), (state, capture0, capture1, capture2,))
                        value_306 = _roots.keep(value_298(value_292, value_295, value_297))
                        value_307 = _Cell(value_306)
                        _roots.operands[-1].append(value_307)
                        value_308 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_290, value_307)
                        _roots.operands[-1].append(value_308)
                        value_309 = _Cell(value_308)
                        _roots.operands[-1].append(value_309)
                        value_310 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_288, value_289, value_309)
                else:
                    pass
            with _roots.heap.statement_context:
                value_311 = local_t2p_l13679_ac64fe8e3c_93.get()
                _roots.operands[-1].append(value_311)
                value_312 = _storage._copy_37f69ecb266d05(value_311, False)
                _roots.operands[-1].append(value_312)
                value_313 = _Cell(value_312)
                _roots.operands[-1].append(value_313)
                value_314 = _Cell("setWindowOpenHandler")
                _roots.operands[-1].append(value_314)
                value_315 = _Cell("setWindowOpenHandler")
                _roots.operands[-1].append(value_315)
                value_316 = local_t2p_l13686_92f5add161_132.get()
                _roots.operands[-1].append(value_316)
                value_317 = _Cell(value_316)
                _roots.operands[-1].append(value_317)
                def value_318(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_88_2b12592eb8(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_319 = capture0.get()
                        value_320 = _Cell(value_319)
                        return value_318(value_320)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_88_2b12592eb8, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_88_2b12592eb8), (state, capture0,))
                value_321 = _roots.keep(value_318(value_317))
                value_322 = _Cell(value_321)
                _roots.operands[-1].append(value_322)
                value_323 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_315, value_322)
                _roots.operands[-1].append(value_323)
                value_324 = _Cell(value_323)
                _roots.operands[-1].append(value_324)
                value_325 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_313, value_314, value_324)
            with _roots.heap.statement_context:
                value_326 = local_t2p_l13679_ac64fe8e3c_93.get()
                _roots.operands[-1].append(value_326)
                value_327 = _storage._copy_37f69ecb266d05(value_326, False)
                _roots.operands[-1].append(value_327)
                value_328 = _Cell(value_327)
                _roots.operands[-1].append(value_328)
                value_329 = _Cell("on")
                _roots.operands[-1].append(value_329)
                value_330 = _Cell("on")
                _roots.operands[-1].append(value_330)
                value_331 = local_t2p_l13679_ac64fe8e3c_93.get()
                _roots.operands[-1].append(value_331)
                value_332 = _storage._copy_37f69ecb266d05(value_331, False)
                _roots.operands[-1].append(value_332)
                value_333 = _Cell(value_332)
                _roots.operands[-1].append(value_333)
                value_334 = local_t2p_l13686_92f5add161_132.get()
                _roots.operands[-1].append(value_334)
                value_335 = _Cell(value_334)
                _roots.operands[-1].append(value_335)
                def value_336(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_90_e4129882e0(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_337 = capture0.get()
                        value_338 = _storage._copy_37f69ecb266d05(value_337, True)
                        value_339 = _Cell(value_338)
                        value_340 = capture1.get()
                        value_341 = _Cell(value_340)
                        return value_336(value_339, value_341)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_90_e4129882e0, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_90_e4129882e0), (state, capture0, capture1,))
                value_342 = _roots.keep(value_336(value_333, value_335))
                value_343 = _Cell(value_342)
                _roots.operands[-1].append(value_343)
                value_344 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_330, value_343)
                _roots.operands[-1].append(value_344)
                value_345 = _Cell(value_344)
                _roots.operands[-1].append(value_345)
                value_346 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_328, value_329, value_345)
            try:
                value_347 = local_t2p_l13677_2e1250e72f_79.get()
                value_348 = _storage._copy_37f69ecb266d05(value_347, False)
                _roots.operands[0].append(value_348)
                return value_348
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_bd86699cb2 = False
def fn_t2p_rt_electron_main_ts_jsElectronMain_9_bd86699cb2(state, local_t2p_l13687_e00a2cd74d_0):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMain_9_bd86699cb2"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_bd86699cb2, unit_583df7cec974, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_bd86699cb2:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_bd86699cb2 = True
    with state._heap.frame(state, (local_t2p_l13687_e00a2cd74d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13687_e00a2cd74d_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_583df7cec974.Type_t2p_rt_electron_window_transitions_ts_Js_246302e526._empty_0
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_electron_main_ts_mainEnvironment__0b2a72b963(state, value_3, value_5, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_a236b28dba = False
def fn_t2p_rt_electron_main_ts_jsElectronMainWi_a236b28dba(state, local_t2p_l13688_c1ad958754_0, local_t2p_l13689_628808e3f6_1, local_t2p_l13690_354e89af5d_2):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainWi_a236b28dba"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_a236b28dba, unit_583df7cec974, unit_73e301235121, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_a236b28dba:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_a236b28dba = True
    with state._heap.frame(state, (local_t2p_l13688_c1ad958754_0, local_t2p_l13689_628808e3f6_1, local_t2p_l13690_354e89af5d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13689_628808e3f6_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_6)
                value_8 = _roots.keep(not (value_7))
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l13690_354e89af5d_2.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                    _roots.operands[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _roots.operands[-1].append(value_12)
                    value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_12)
                    value_14 = _roots.keep(not (value_13))
                    value_9 = value_14
                if value_9:
                    with _roots.heap.statement_context:
                        value_15 = _Cell("t2p: Electron main timers require a callable scheduler and cancellation pair")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_15)
                        _roots.operands[-1].append(value_16)
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = local_t2p_l13688_c1ad958754_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l13689_628808e3f6_1.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l13690_354e89af5d_2.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_583df7cec974.Type_t2p_rt_electron_window_transitions_ts_Js_246302e526._empty_0
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = fn_t2p_rt_electron_main_ts_mainEnvironment__0b2a72b963(state, value_18, value_21, value_24, value_26)
                _roots.operands[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_5461d64859 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainWi_5461d64859(state, local_t2p_l13691_97c18618d6_0, local_t2p_l13692_57b9e43f5c_1, local_t2p_l13693_fbc544edfa_2, local_t2p_l13694_50b6883dea_3):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainWi_5461d64859"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_5461d64859, unit_583df7cec974, unit_73e301235121, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_5461d64859:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_5461d64859 = True
    with state._heap.frame(state, (local_t2p_l13691_97c18618d6_0, local_t2p_l13692_57b9e43f5c_1, local_t2p_l13693_fbc544edfa_2, local_t2p_l13694_50b6883dea_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13691_97c18618d6_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = value_7 != "darwin"
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = _Cell("t2p: window transition methods require the selected Darwin profile")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
                        _roots.operands[-1].append(value_10)
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l13692_57b9e43f5c_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_13)
                value_15 = _roots.keep(not (value_14))
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l13693_fbc544edfa_2.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _roots.operands[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _roots.operands[-1].append(value_19)
                    value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_19)
                    value_21 = _roots.keep(not (value_20))
                    value_16 = value_21
                if value_16:
                    with _roots.heap.statement_context:
                        value_22 = _Cell("t2p: Electron window timers require callable schedule and cancel")
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_22)
                        _roots.operands[-1].append(value_23)
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l13691_97c18618d6_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l13692_57b9e43f5c_1.get()
                _roots.operands[-1].append(value_26)
                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l13693_fbc544edfa_2.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l13694_50b6883dea_3.get()
                _roots.operands[-1].append(value_32)
                value_33 = value_32
                _roots.operands[-1].append(value_33)
                value_34 = unit_583df7cec974.Type_t2p_rt_electron_window_transitions_ts_Js_246302e526(1, (value_33,))
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = fn_t2p_rt_electron_main_ts_mainEnvironment__0b2a72b963(state, value_25, value_28, value_31, value_35)
                _roots.operands[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_mainEnvironment__0b2a72b963 = False
def fn_t2p_rt_electron_main_ts_mainEnvironment__0b2a72b963(state, local_t2p_l13695_495e83068c_0, local_t2p_l13696_00409f0227_1, local_t2p_l13697_8a07e136b2_2, local_t2p_l13698_52ebf1210d_3):
    "Generated function: fn_t2p_rt_electron_main_ts_mainEnvironment__0b2a72b963"
    global _linked_fn_t2p_rt_electron_main_ts_mainEnvironment__0b2a72b963, unit_0b3ca18efdac, unit_232313f05355, unit_3d0c4d3b503e, unit_3d3b7cf4586c, unit_3eb77e304436, unit_4af26af0e95d, unit_51fda80c043a, unit_583df7cec974, unit_59bd8e19b0fc, unit_6cd19567df97, unit_6ec0dbd18efc, unit_73e301235121, unit_7687066f878b, unit_76da72ea933b, unit_7b538c3c2577, unit_8214ab73f18b, unit_8a4da01f0481, unit_8bbb157562b1, unit_978244ecfe9e, unit_99ce90b43d1a, unit_a2eb108baab0, unit_a3f5c78ce292, unit_ade2c7ca0b21, unit_c2ac3f5fb2c9, unit_c790a5ee1f15, unit_d31aac0c3202, unit_f352d4d30781, unit_6801f094a807
    if not _linked_fn_t2p_rt_electron_main_ts_mainEnvironment__0b2a72b963:
        from pcc_electron.runtime.units.runtime_source import electron_theme_376882be75 as unit_0b3ca18efdac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source import electron_session_f1f64b73b0 as unit_3d3b7cf4586c
        from pcc_electron.runtime.units.runtime_source import electron_media_preferences_411700423f as unit_3eb77e304436
        from pcc_electron.runtime.units.runtime_source import electron_shell_835778eeb0 as unit_4af26af0e95d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        from pcc_electron.runtime.units.runtime_source import electron_power_d50c9e9ebc as unit_6cd19567df97
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import standard_globals_36d2477e07 as unit_7687066f878b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_electron.runtime.units.runtime_source import electron_dialog_7b1d0d10e9 as unit_7b538c3c2577
        from pcc_electron.runtime.units.runtime_source import electron_event_1eb9ab9214 as unit_8214ab73f18b
        from pcc_electron.runtime.units.runtime_source import electron_native_image_f7016707c9 as unit_8a4da01f0481
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import electron_clipboard_08d40eb3ec as unit_99ce90b43d1a
        from pcc_electron.runtime.units.runtime_source import electron_tray_e81b3e9854 as unit_a2eb108baab0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source import electron_main_paths_8d0ca94ca6 as unit_ade2c7ca0b21
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        from pcc_electron.runtime.units.runtime_source import electron_protocol_3bee5fda53 as unit_d31aac0c3202
        from pcc_electron.runtime.units.runtime_source import electron_main_metadata_5cbf3b28a1 as unit_f352d4d30781
        from pcc_node_runtime.runtime.units.runtime_source import electron_node_uuid_c5f313b1c0 as unit_6801f094a807
        _linked_fn_t2p_rt_electron_main_ts_mainEnvironment__0b2a72b963 = True
    with state._heap.frame(state, (local_t2p_l13695_495e83068c_0, local_t2p_l13696_00409f0227_1, local_t2p_l13697_8a07e136b2_2, local_t2p_l13698_52ebf1210d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13695_495e83068c_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = value_7 != "darwin"
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l13695_495e83068c_0.get()
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                    value_13 = value_12 != "linux"
                    value_9 = value_13
                if value_9:
                    with _roots.heap.statement_context:
                        value_14 = _Cell("t2p: this main path/URL host profile needs independent admission")
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_14)
                        _roots.operands[-1].append(value_15)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_16 = [_Cell(item) for item in ("Object", "Reflect", "Date", "Array", "String", "Number", "Boolean", "JSON", "Promise", "Error", "AggregateError", "TypeError", "RangeError", "ReferenceError", "SyntaxError", "Symbol", "Map", "Set", "WeakMap", "WeakSet", "parseInt", "parseFloat", "isNaN", "isFinite", "undefined", "NaN", "Infinity", "URL", "process", "globalThis",)]
                        value_17 = _Vector(value_16, 30)
                        local_t2p_l13699_aaf95d29d5_17 = _roots.bind(_Cell(value_17))
                    finally:
                        _roots.heap.poll()
                    value_19 = _roots.keep(local_t2p_l13699_aaf95d29d5_17)
                    value_20 = _roots.keep(value_19)
                local_t2p_l13700_85e05d1045_20 = _roots.bind(_Cell(value_20))
            try:
                value_22 = local_t2p_l13700_85e05d1045_20.get()
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                local_t2p_l13701_ed2c3cf71e_26 = value_26
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_28 = local_t2p_l13696_00409f0227_1.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                value_30 = value_29 != 0
                if value_30:
                    with _roots.heap.statement_context:
                        value_31 = local_t2p_l13700_85e05d1045_20.get()
                        _roots.operands[-1].append(value_31)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _roots.keep(value_32.capacity)
                        try:
                            value_32.cells.append(_Cell("setTimeout"))
                            value_34 = _roots.keep(len(value_32.cells))
                            value_32.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                            if value_32.capacity != value_33:
                                value_32.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    with _roots.heap.statement_context:
                        value_35 = local_t2p_l13700_85e05d1045_20.get()
                        _roots.operands[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _roots.keep(value_36.capacity)
                        try:
                            value_36.cells.append(_Cell("clearTimeout"))
                            value_38 = _roots.keep(len(value_36.cells))
                            value_36.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                            if value_36.capacity != value_37:
                                value_36.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_39 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell("Electron main global")
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l13700_85e05d1045_20.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(False)
                _roots.operands[-1].append(value_46)
                value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_42, value_43, value_45, value_46)
                _roots.operands[-1].append(value_47)
                local_t2p_l13702_b4b00e12da_47 = _roots.bind(_Cell(value_47))
            with _roots.heap.statement_context:
                value_49 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_50)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = _Cell("Electron app")
                _roots.operands[-1].append(value_53)
                with _roots.heap.scope_context:
                    try:
                        value_54 = _Cell("getAppPath")
                        value_55 = _Vector([value_54], 1)
                        local_t2p_l13703_72b1f920ce_55 = _roots.bind(_Cell(value_55))
                    finally:
                        _roots.heap.poll()
                    value_57 = _roots.keep(local_t2p_l13703_72b1f920ce_55)
                    value_58 = _roots.keep(value_57)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(False)
                _roots.operands[-1].append(value_60)
                value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_52, value_53, value_59, value_60)
                _roots.operands[-1].append(value_61)
                local_t2p_l13704_de5569e9d5_61 = _roots.bind(_Cell(value_61))
            with _roots.heap.statement_context:
                value_63 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_64)
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell("Electron main process")
                _roots.operands[-1].append(value_67)
                with _roots.heap.scope_context:
                    try:
                        value_68 = _Cell("platform")
                        value_69 = _Vector([value_68], 1)
                        local_t2p_l13705_449fb7881a_69 = _roots.bind(_Cell(value_69))
                    finally:
                        _roots.heap.poll()
                    value_71 = _roots.keep(local_t2p_l13705_449fb7881a_69)
                    value_72 = _roots.keep(value_71)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(False)
                _roots.operands[-1].append(value_74)
                value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_66, value_67, value_73, value_74)
                _roots.operands[-1].append(value_75)
                local_t2p_l13706_a69fad5ba0_75 = _roots.bind(_Cell(value_75))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        def value_77():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_main_ts_t2p_static_fn_11_63bc72f9e4(state, _Cell(argument0))
                            def clone():
                                return value_77()
                            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_11_63bc72f9e4, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_11_63bc72f9e4), (state, ))
                        value_78 = _roots.keep(value_77())
                        value_79 = _roots.keep(unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_78))
                        local_t2p_l13707_777f3f462b_79 = _roots.bind(_Cell(value_79))
                    value_81 = _roots.keep(local_t2p_l13707_777f3f462b_79)
                    value_82 = _roots.keep(value_81)
                local_t2p_l13708_fb5cf3c3a3_82 = _roots.bind(_Cell(value_82))
            with _roots.heap.statement_context:
                value_84 = unit_ade2c7ca0b21.fn_t2p_rt_electron_main_paths_ts_jsMainPath_c41fa67d64(state)
                _roots.operands[-1].append(value_84)
                local_t2p_l13709_b99b901a37_84 = _roots.bind(_Cell(value_84))
            with _roots.heap.statement_context:
                value_86 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf(state)
                _roots.operands[-1].append(value_86)
                local_t2p_l13710_11641fe703_86 = _roots.bind(_Cell(value_86))
            with _roots.heap.statement_context:
                value_88 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2(state)
                _roots.operands[-1].append(value_88)
                local_t2p_l13711_6b678f1879_88 = _roots.bind(_Cell(value_88))
            with _roots.heap.statement_context:
                value_90 = local_t2p_l13702_b4b00e12da_47.get()
                _roots.operands[-1].append(value_90)
                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                _roots.operands[-1].append(value_91)
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87(state, value_92)
                _roots.operands[-1].append(value_93)
                local_t2p_l13712_1853ca4193_93 = _roots.bind(_Cell(value_93))
            with _roots.heap.statement_context:
                value_95 = local_t2p_l13710_11641fe703_86.get()
                _roots.operands[-1].append(value_95)
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                _roots.operands[-1].append(value_96)
                value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                _roots.operands[-1].append(value_97)
                value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                _roots.operands[-1].append(value_98)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                value_100 = unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675(state, value_99)
                _roots.operands[-1].append(value_100)
                local_t2p_l13713_80640aa5a5_100 = _roots.bind(_Cell(value_100))
            with _roots.heap.statement_context:
                value_102 = local_t2p_l13708_fb5cf3c3a3_82.get()
                _roots.operands[-1].append(value_102)
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                value_104 = local_t2p_l13702_b4b00e12da_47.get()
                _roots.operands[-1].append(value_104)
                value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                _roots.operands[-1].append(value_105)
                value_106 = _Cell(value_105)
                _roots.operands[-1].append(value_106)
                value_107 = unit_d31aac0c3202.fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b(state, value_103, value_106)
                _roots.operands[-1].append(value_107)
                local_t2p_l13714_fbf39d31eb_107 = _roots.bind(_Cell(value_107))
            with _roots.heap.statement_context:
                value_109 = local_t2p_l13708_fb5cf3c3a3_82.get()
                _roots.operands[-1].append(value_109)
                value_110 = _Cell(value_109)
                _roots.operands[-1].append(value_110)
                value_111 = local_t2p_l13714_fbf39d31eb_107.get()
                _roots.operands[-1].append(value_111)
                value_112 = _Cell(value_111)
                _roots.operands[-1].append(value_112)
                value_113 = local_t2p_l13710_11641fe703_86.get()
                _roots.operands[-1].append(value_113)
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113.get()
                _roots.operands[-1].append(value_114)
                value_115 = (value_114._fields[1].get() if value_114._addressed & (1 << 1) else value_114._fields[1])
                _roots.operands[-1].append(value_115)
                value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                _roots.operands[-1].append(value_116)
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_118)
                value_119 = _Cell(value_118)
                _roots.operands[-1].append(value_119)
                value_120 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_119)
                _roots.operands[-1].append(value_120)
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = unit_3d3b7cf4586c.fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731(state, value_110, value_112, value_117, value_121)
                _roots.operands[-1].append(value_122)
                local_t2p_l13715_066364c999_122 = _roots.bind(_Cell(value_122))
            with _roots.heap.statement_context:
                value_124 = local_t2p_l13698_52ebf1210d_3.get()
                _roots.operands[-1].append(value_124)
                value_125 = _storage._copy_ac1bd270f35fe2(value_124, False)
                _roots.operands[-1].append(value_125)
                value_126 = _Cell(value_125)
                _roots.operands[-1].append(value_126)
                value_127 = local_t2p_l13708_fb5cf3c3a3_82.get()
                _roots.operands[-1].append(value_127)
                value_128 = _Cell(value_127)
                _roots.operands[-1].append(value_128)
                value_129 = local_t2p_l13710_11641fe703_86.get()
                _roots.operands[-1].append(value_129)
                if value_129 is None:
                    raise PortableFault(1, None)
                value_130 = value_129.get()
                _roots.operands[-1].append(value_130)
                value_131 = (value_130._fields[0].get() if value_130._addressed & (1 << 0) else value_130._fields[0])
                _roots.operands[-1].append(value_131)
                value_132 = _Cell(value_131)
                _roots.operands[-1].append(value_132)
                value_133 = local_t2p_l13711_6b678f1879_88.get()
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_a09be47576(state, value_126, value_128, value_132, value_134)
                _roots.operands[-1].append(value_135)
                local_t2p_l13716_0379b99692_135 = _roots.bind(_Cell(value_135))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_137 = local_t2p_l13702_b4b00e12da_47.get()
                        _roots.operands[-1].append(value_137)
                        value_138 = _storage._copy_37f69ecb266d05(value_137, False)
                        _roots.operands[-1].append(value_138)
                        value_139 = local_t2p_l13704_de5569e9d5_61.get()
                        _roots.operands[-1].append(value_139)
                        value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                        _roots.operands[-1].append(value_140)
                        value_141 = local_t2p_l13716_0379b99692_135.get()
                        _roots.operands[-1].append(value_141)
                        value_142 = _storage._copy_d3a5a68f08cd9b(value_141, False)
                        _roots.operands[-1].append(value_142)
                        value_143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_143)
                        value_144 = local_t2p_l13706_a69fad5ba0_75.get()
                        _roots.operands[-1].append(value_144)
                        value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                        _roots.operands[-1].append(value_145)
                        value_146 = local_t2p_l13709_b99b901a37_84.get()
                        _roots.operands[-1].append(value_146)
                        value_147 = local_t2p_l13708_fb5cf3c3a3_82.get()
                        _roots.operands[-1].append(value_147)
                        value_148 = local_t2p_l13708_fb5cf3c3a3_82.get()
                        _roots.operands[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _roots.operands[-1].append(value_149)
                        value_150 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c(state, value_149)
                        _roots.operands[-1].append(value_150)
                        value_151 = local_t2p_l13695_495e83068c_0.get()
                        _roots.operands[-1].append(value_151)
                        with _roots.heap.scope_context:
                            try:
                                value_152 = _Vector([], 0)
                                local_t2p_l13717_473fee1bd9_152 = _roots.bind(_Cell(value_152))
                            finally:
                                _roots.heap.poll()
                            value_154 = _roots.keep(local_t2p_l13717_473fee1bd9_152)
                            value_155 = _roots.keep(value_154)
                        value_156 = unit_99ce90b43d1a.fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b(state)
                        _roots.operands[-1].append(value_156)
                        value_157 = unit_7b538c3c2577.fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc(state)
                        _roots.operands[-1].append(value_157)
                        value_158 = local_t2p_l13714_fbf39d31eb_107.get()
                        _roots.operands[-1].append(value_158)
                        value_159 = local_t2p_l13715_066364c999_122.get()
                        _roots.operands[-1].append(value_159)
                        value_160 = local_t2p_l13710_11641fe703_86.get()
                        _roots.operands[-1].append(value_160)
                        if value_160 is None:
                            raise PortableFault(1, None)
                        value_161 = value_160.get()
                        _roots.operands[-1].append(value_161)
                        value_162 = (value_161._fields[1].get() if value_161._addressed & (1 << 1) else value_161._fields[1])
                        _roots.operands[-1].append(value_162)
                        value_163 = _storage._copy_37f69ecb266d05(value_162, False)
                        _roots.operands[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _roots.operands[-1].append(value_164)
                        value_165 = unit_3eb77e304436.fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2(state, value_164)
                        _roots.operands[-1].append(value_165)
                        value_166 = unit_4af26af0e95d.fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff(state)
                        _roots.operands[-1].append(value_166)
                        value_167 = unit_6801f094a807.fn_t2p_rt_electron_node_uuid_ts_jsElectronN_41b35d76d1(state)
                        _roots.operands[-1].append(value_167)
                        value_168 = local_t2p_l13713_80640aa5a5_100.get()
                        _roots.operands[-1].append(value_168)
                        value_169 = local_t2p_l13708_fb5cf3c3a3_82.get()
                        _roots.operands[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        value_171 = local_t2p_l13710_11641fe703_86.get()
                        _roots.operands[-1].append(value_171)
                        if value_171 is None:
                            raise PortableFault(1, None)
                        value_172 = value_171.get()
                        _roots.operands[-1].append(value_172)
                        value_173 = (value_172._fields[0].get() if value_172._addressed & (1 << 0) else value_172._fields[0])
                        _roots.operands[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _roots.operands[-1].append(value_174)
                        value_175 = unit_6cd19567df97.fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc(state, value_170, value_174)
                        _roots.operands[-1].append(value_175)
                        value_176 = local_t2p_l13712_1853ca4193_93.get()
                        _roots.operands[-1].append(value_176)
                        value_177 = local_t2p_l13712_1853ca4193_93.get()
                        _roots.operands[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _roots.operands[-1].append(value_178)
                        value_179 = local_t2p_l13713_80640aa5a5_100.get()
                        _roots.operands[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        value_181 = local_t2p_l13710_11641fe703_86.get()
                        _roots.operands[-1].append(value_181)
                        if value_181 is None:
                            raise PortableFault(1, None)
                        value_182 = value_181.get()
                        _roots.operands[-1].append(value_182)
                        value_183 = (value_182._fields[1].get() if value_182._addressed & (1 << 1) else value_182._fields[1])
                        _roots.operands[-1].append(value_183)
                        value_184 = _storage._copy_37f69ecb266d05(value_183, False)
                        _roots.operands[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        value_186 = local_t2p_l13708_fb5cf3c3a3_82.get()
                        _roots.operands[-1].append(value_186)
                        value_187 = _Cell(value_186)
                        _roots.operands[-1].append(value_187)
                        value_188 = unit_a2eb108baab0.fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c(state, value_178, value_180, value_185, value_187)
                        _roots.operands[-1].append(value_188)
                        value_189 = local_t2p_l13711_6b678f1879_88.get()
                        _roots.operands[-1].append(value_189)
                        value_190 = local_t2p_l13710_11641fe703_86.get()
                        _roots.operands[-1].append(value_190)
                        if value_190 is None:
                            raise PortableFault(1, None)
                        value_191 = value_190.get()
                        _roots.operands[-1].append(value_191)
                        value_192 = (value_191._fields[1].get() if value_191._addressed & (1 << 1) else value_191._fields[1])
                        _roots.operands[-1].append(value_192)
                        value_193 = _storage._copy_37f69ecb266d05(value_192, False)
                        _roots.operands[-1].append(value_193)
                        value_194 = _Cell(value_193)
                        _roots.operands[-1].append(value_194)
                        value_195 = local_t2p_l13711_6b678f1879_88.get()
                        _roots.operands[-1].append(value_195)
                        value_196 = _Cell(value_195)
                        _roots.operands[-1].append(value_196)
                        value_197 = local_t2p_l13708_fb5cf3c3a3_82.get()
                        _roots.operands[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _roots.operands[-1].append(value_198)
                        value_199 = local_t2p_l13702_b4b00e12da_47.get()
                        _roots.operands[-1].append(value_199)
                        value_200 = _storage._copy_37f69ecb266d05(value_199, False)
                        _roots.operands[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _roots.operands[-1].append(value_201)
                        value_202 = unit_0b3ca18efdac.fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c(state, value_194, value_196, value_198, value_201)
                        _roots.operands[-1].append(value_202)
                        value_203 = _roots.keep(Type_t2p_rt_electron_main_ts_JsElectronMain_3_a92a1f3c45(value_138, value_140, value_143, value_145, value_146, value_147, value_150, value_151, value_155, value_156, value_157, value_158, value_159, value_165, value_166, value_167, value_168, value_175, value_176, value_188, value_202, value_189, value_142, True))
                        local_t2p_l13718_adb033f3ca_203 = _roots.bind(_Cell(value_203))
                    value_205 = _roots.keep(local_t2p_l13718_adb033f3ca_203)
                    value_206 = _roots.keep(value_205)
                local_t2p_l13719_4aa95c4d8c_206 = _roots.bind(_Cell(value_206))
            with _roots.heap.statement_context:
                value_208 = _roots.keep(None)
                try:
                    value_210 = local_t2p_l13708_fb5cf3c3a3_82.get()
                    _roots.operands[-1].append(value_210)
                    if value_210 is None:
                        raise PortableFault(1, None)
                    value_211 = value_210.get()
                    _roots.operands[-1].append(value_211)
                    value_209 = value_211
                except PortableFault as value_212:
                    value_208 = value_212
                    value_209 = None
                value_213 = local_t2p_l13719_4aa95c4d8c_206.get()
                _roots.operands[-1].append(value_213)
                value_214 = _Cell(value_213)
                _roots.operands[-1].append(value_214)
                def value_215(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_12_21b65e288e(state, capture0, _Cell(argument1))
                    def clone():
                        value_216 = capture0.get()
                        value_217 = _Cell(value_216)
                        return value_215(value_217)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_12_21b65e288e, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_12_21b65e288e), (state, capture0,))
                value_218 = _roots.keep(value_215(value_214))
                if value_208 is not None:
                    raise value_208
                value_209._cell(0).value = value_218
            with _roots.heap.statement_context:
                try:
                    local_t2p_l13720_e93d9237da_218 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_220 = local_t2p_l13720_e93d9237da_218
                            value_221 = local_t2p_l13701_ed2c3cf71e_26
                            value_222 = value_220 < value_221
                            value_223 = value_222
                        finally:
                            _roots.heap.poll()
                        if not value_223:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_224 = local_t2p_l13702_b4b00e12da_47.get()
                                _roots.operands[-1].append(value_224)
                                value_225 = _storage._copy_37f69ecb266d05(value_224, False)
                                _roots.operands[-1].append(value_225)
                                value_226 = _Cell(value_225)
                                _roots.operands[-1].append(value_226)
                                value_227 = local_t2p_l13700_85e05d1045_20.get()
                                _roots.operands[-1].append(value_227)
                                if value_227 is None:
                                    raise PortableFault(1, None)
                                value_228 = value_227.get()
                                _roots.operands[-1].append(value_228)
                                value_229 = local_t2p_l13720_e93d9237da_218
                                value_230 = _roots.keep(value_229)
                                if math.isnan(value_230):
                                    value_230 = 0
                                elif math.isinf(value_230):
                                    value_230 = ((1 << 64) - 1) if value_230 > 0 else 0
                                else:
                                    value_230 = int(value_230)
                                value_231 = int(value_230) & ((1 << 64) - 1)
                                if value_231 < 0 or value_231 >= len(value_228.cells):
                                    raise PortableFault(1, None)
                                value_232 = value_228.cells[value_231].get()
                                value_233 = _Cell(value_232)
                                _roots.operands[-1].append(value_233)
                                value_234 = local_t2p_l13700_85e05d1045_20.get()
                                _roots.operands[-1].append(value_234)
                                if value_234 is None:
                                    raise PortableFault(1, None)
                                value_235 = value_234.get()
                                _roots.operands[-1].append(value_235)
                                value_236 = local_t2p_l13720_e93d9237da_218
                                value_237 = _roots.keep(value_236)
                                if math.isnan(value_237):
                                    value_237 = 0
                                elif math.isinf(value_237):
                                    value_237 = ((1 << 64) - 1) if value_237 > 0 else 0
                                else:
                                    value_237 = int(value_237)
                                value_238 = int(value_237) & ((1 << 64) - 1)
                                if value_238 < 0 or value_238 >= len(value_235.cells):
                                    raise PortableFault(1, None)
                                value_239 = value_235.cells[value_238].get()
                                value_240 = _Cell(value_239)
                                _roots.operands[-1].append(value_240)
                                value_241 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_68e730b0f9(state, value_240)
                                _roots.operands[-1].append(value_241)
                                value_242 = _Cell(value_241)
                                _roots.operands[-1].append(value_242)
                                value_243 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_226, value_233, value_242)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_244 = local_t2p_l13720_e93d9237da_218
                                value_245 = value_244 + 1.0
                                local_t2p_l13720_e93d9237da_218 = value_245
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_246 = local_t2p_l13696_00409f0227_1.get()
                _roots.operands[-1].append(value_246)
                value_247 = _storage._read_tag_37f69ecb266d05(value_246, _roots.operands[-1])
                value_248 = value_247 != 0
                if value_248:
                    with _roots.heap.statement_context:
                        value_249 = local_t2p_l13702_b4b00e12da_47.get()
                        _roots.operands[-1].append(value_249)
                        value_250 = _storage._copy_37f69ecb266d05(value_249, False)
                        _roots.operands[-1].append(value_250)
                        value_251 = _Cell(value_250)
                        _roots.operands[-1].append(value_251)
                        value_252 = _Cell("setTimeout")
                        _roots.operands[-1].append(value_252)
                        value_253 = local_t2p_l13696_00409f0227_1.get()
                        _roots.operands[-1].append(value_253)
                        value_254 = _storage._copy_37f69ecb266d05(value_253, False)
                        _roots.operands[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _roots.operands[-1].append(value_255)
                        value_256 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_251, value_252, value_255)
                    with _roots.heap.statement_context:
                        value_257 = local_t2p_l13702_b4b00e12da_47.get()
                        _roots.operands[-1].append(value_257)
                        value_258 = _storage._copy_37f69ecb266d05(value_257, False)
                        _roots.operands[-1].append(value_258)
                        value_259 = _Cell(value_258)
                        _roots.operands[-1].append(value_259)
                        value_260 = _Cell("clearTimeout")
                        _roots.operands[-1].append(value_260)
                        value_261 = local_t2p_l13697_8a07e136b2_2.get()
                        _roots.operands[-1].append(value_261)
                        value_262 = _storage._copy_37f69ecb266d05(value_261, False)
                        _roots.operands[-1].append(value_262)
                        value_263 = _Cell(value_262)
                        _roots.operands[-1].append(value_263)
                        value_264 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_259, value_260, value_263)
                else:
                    pass
            with _roots.heap.statement_context:
                value_265 = local_t2p_l13702_b4b00e12da_47.get()
                _roots.operands[-1].append(value_265)
                value_266 = _storage._copy_37f69ecb266d05(value_265, False)
                _roots.operands[-1].append(value_266)
                value_267 = _Cell(value_266)
                _roots.operands[-1].append(value_267)
                value_268 = _Cell("globalThis")
                _roots.operands[-1].append(value_268)
                value_269 = local_t2p_l13702_b4b00e12da_47.get()
                _roots.operands[-1].append(value_269)
                value_270 = _storage._copy_37f69ecb266d05(value_269, False)
                _roots.operands[-1].append(value_270)
                value_271 = _Cell(value_270)
                _roots.operands[-1].append(value_271)
                value_272 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_267, value_268, value_271)
            with _roots.heap.statement_context:
                value_273 = local_t2p_l13702_b4b00e12da_47.get()
                _roots.operands[-1].append(value_273)
                value_274 = _storage._copy_37f69ecb266d05(value_273, False)
                _roots.operands[-1].append(value_274)
                value_275 = _Cell(value_274)
                _roots.operands[-1].append(value_275)
                value_276 = _Cell("process")
                _roots.operands[-1].append(value_276)
                value_277 = local_t2p_l13706_a69fad5ba0_75.get()
                _roots.operands[-1].append(value_277)
                value_278 = _storage._copy_37f69ecb266d05(value_277, False)
                _roots.operands[-1].append(value_278)
                value_279 = _Cell(value_278)
                _roots.operands[-1].append(value_279)
                value_280 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_275, value_276, value_279)
            with _roots.heap.statement_context:
                value_281 = local_t2p_l13702_b4b00e12da_47.get()
                _roots.operands[-1].append(value_281)
                value_282 = _storage._copy_37f69ecb266d05(value_281, False)
                _roots.operands[-1].append(value_282)
                value_283 = _Cell(value_282)
                _roots.operands[-1].append(value_283)
                value_284 = _Cell("URL")
                _roots.operands[-1].append(value_284)
                value_285 = local_t2p_l13709_b99b901a37_84.get()
                _roots.operands[-1].append(value_285)
                if value_285 is None:
                    raise PortableFault(1, None)
                value_286 = value_285.get()
                _roots.operands[-1].append(value_286)
                value_287 = (value_286._fields[0].get() if value_286._addressed & (1 << 0) else value_286._fields[0])
                _roots.operands[-1].append(value_287)
                value_288 = _storage._copy_37f69ecb266d05(value_287, False)
                _roots.operands[-1].append(value_288)
                value_289 = _Cell(value_288)
                _roots.operands[-1].append(value_289)
                value_290 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_283, value_284, value_289)
            with _roots.heap.statement_context:
                value_291 = local_t2p_l13702_b4b00e12da_47.get()
                _roots.operands[-1].append(value_291)
                value_292 = _storage._copy_37f69ecb266d05(value_291, False)
                _roots.operands[-1].append(value_292)
                value_293 = _Cell(value_292)
                _roots.operands[-1].append(value_293)
                value_294 = _Cell("NaN")
                _roots.operands[-1].append(value_294)
                if 0.0 == 0.0:
                    value_295 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_295 = 0.0 / 0.0
                value_296 = _Cell(value_295)
                _roots.operands[-1].append(value_296)
                value_297 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_296)
                _roots.operands[-1].append(value_297)
                value_298 = _Cell(value_297)
                _roots.operands[-1].append(value_298)
                value_299 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_293, value_294, value_298)
            with _roots.heap.statement_context:
                value_300 = local_t2p_l13702_b4b00e12da_47.get()
                _roots.operands[-1].append(value_300)
                value_301 = _storage._copy_37f69ecb266d05(value_300, False)
                _roots.operands[-1].append(value_301)
                value_302 = _Cell(value_301)
                _roots.operands[-1].append(value_302)
                value_303 = _Cell("Infinity")
                _roots.operands[-1].append(value_303)
                if 0.0 == 0.0:
                    value_304 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_304 = 1.0 / 0.0
                value_305 = _Cell(value_304)
                _roots.operands[-1].append(value_305)
                value_306 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_305)
                _roots.operands[-1].append(value_306)
                value_307 = _Cell(value_306)
                _roots.operands[-1].append(value_307)
                value_308 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_302, value_303, value_307)
            with _roots.heap.statement_context:
                value_309 = local_t2p_l13706_a69fad5ba0_75.get()
                _roots.operands[-1].append(value_309)
                value_310 = _storage._copy_37f69ecb266d05(value_309, False)
                _roots.operands[-1].append(value_310)
                value_311 = _Cell(value_310)
                _roots.operands[-1].append(value_311)
                value_312 = _Cell("platform")
                _roots.operands[-1].append(value_312)
                value_313 = local_t2p_l13695_495e83068c_0.get()
                _roots.operands[-1].append(value_313)
                if value_313 is None:
                    raise PortableFault(1, None)
                value_314 = value_313.get()
                _roots.operands[-1].append(value_314)
                value_315 = (value_314._fields[1].get() if value_314._addressed & (1 << 1) else value_314._fields[1])
                value_316 = _Cell(value_315)
                _roots.operands[-1].append(value_316)
                value_317 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_316)
                _roots.operands[-1].append(value_317)
                value_318 = _Cell(value_317)
                _roots.operands[-1].append(value_318)
                value_319 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_311, value_312, value_318)
            with _roots.heap.statement_context:
                value_320 = local_t2p_l13704_de5569e9d5_61.get()
                _roots.operands[-1].append(value_320)
                value_321 = _storage._copy_37f69ecb266d05(value_320, False)
                _roots.operands[-1].append(value_321)
                value_322 = _Cell(value_321)
                _roots.operands[-1].append(value_322)
                value_323 = _Cell("getAppPath")
                _roots.operands[-1].append(value_323)
                value_324 = _Cell("getAppPath")
                _roots.operands[-1].append(value_324)
                value_325 = local_t2p_l13695_495e83068c_0.get()
                _roots.operands[-1].append(value_325)
                value_326 = _Cell(value_325)
                _roots.operands[-1].append(value_326)
                def value_327(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_12_d94ad99969(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_328 = capture0.get()
                        value_329 = _Cell(value_328)
                        return value_327(value_329)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_12_d94ad99969, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_12_d94ad99969), (state, capture0,))
                value_330 = _roots.keep(value_327(value_326))
                value_331 = _Cell(value_330)
                _roots.operands[-1].append(value_331)
                value_332 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_324, value_331)
                _roots.operands[-1].append(value_332)
                value_333 = _Cell(value_332)
                _roots.operands[-1].append(value_333)
                value_334 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_322, value_323, value_333)
            with _roots.heap.statement_context:
                value_335 = _Cell("BrowserWindow")
                _roots.operands[-1].append(value_335)
                value_336 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, value_335)
                _roots.operands[-1].append(value_336)
                local_t2p_l13721_f987af5993_336 = _roots.bind(_Cell(value_336))
            with _roots.heap.statement_context:
                value_338 = local_t2p_l13716_0379b99692_135.get()
                _roots.operands[-1].append(value_338)
                value_339 = _storage._copy_d3a5a68f08cd9b(value_338, False)
                _roots.operands[-1].append(value_339)
                value_340 = _Cell(value_339)
                _roots.operands[-1].append(value_340)
                value_341 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec(state, value_340)
                _roots.operands[-1].append(value_341)
                local_t2p_l13722_707a520d6a_341 = _roots.bind(_Cell(value_341))
            with _roots.heap.statement_context:
                value_343 = local_t2p_l13721_f987af5993_336.get()
                _roots.operands[-1].append(value_343)
                if value_343 is None:
                    raise PortableFault(1, None)
                value_344 = value_343.get()
                _roots.operands[-1].append(value_344)
                value_345 = (value_344._fields[0].get() if value_344._addressed & (1 << 0) else value_344._fields[0])
                value_346 = _Cell(value_345)
                _roots.operands[-1].append(value_346)
                value_347 = local_t2p_l13721_f987af5993_336.get()
                _roots.operands[-1].append(value_347)
                if value_347 is None:
                    raise PortableFault(1, None)
                value_348 = value_347.get()
                _roots.operands[-1].append(value_348)
                value_349 = (value_348._fields[1].get() if value_348._addressed & (1 << 1) else value_348._fields[1])
                value_350 = _Cell(value_349)
                _roots.operands[-1].append(value_350)
                def value_351():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_13_09848ed9c4(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_351()
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_13_09848ed9c4, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_13_09848ed9c4), (state, ))
                value_352 = _roots.keep(value_351())
                value_353 = _Cell(value_352)
                _roots.operands[-1].append(value_353)
                value_354 = local_t2p_l13719_4aa95c4d8c_206.get()
                _roots.operands[-1].append(value_354)
                value_355 = _Cell(value_354)
                _roots.operands[-1].append(value_355)
                def value_356(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_13_aafeec4eba(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_357 = capture0.get()
                        value_358 = _Cell(value_357)
                        return value_356(value_358)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_13_aafeec4eba, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_13_aafeec4eba), (state, capture0,))
                value_359 = _roots.keep(value_356(value_355))
                value_360 = _Cell(value_359)
                _roots.operands[-1].append(value_360)
                value_361 = local_t2p_l13721_f987af5993_336.get()
                _roots.operands[-1].append(value_361)
                if value_361 is None:
                    raise PortableFault(1, None)
                value_362 = value_361.get()
                _roots.operands[-1].append(value_362)
                value_363 = (value_362._fields[2].get() if value_362._addressed & (1 << 2) else value_362._fields[2])
                value_364 = _Cell(value_363)
                _roots.operands[-1].append(value_364)
                value_365 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, value_346, value_350, value_353, value_360, value_364)
                _roots.operands[-1].append(value_365)
                local_t2p_l13723_d77632ae2e_365 = _roots.bind(_Cell(value_365))
            with _roots.heap.statement_context:
                value_367 = local_t2p_l13723_d77632ae2e_365.get()
                _roots.operands[-1].append(value_367)
                value_368 = _storage._read_tag_37f69ecb266d05(value_367, _roots.operands[-1])
                value_369 = value_368 == 6
                if value_369:
                    with _roots.heap.statement_context:
                        value_370 = local_t2p_l13723_d77632ae2e_365.get()
                        _roots.operands[-1].append(value_370)
                        if value_370.tag != 6:
                            raise PortableFault(1, None)
                        value_371 = value_370._read(0)
                        _roots.operands[-1].append(value_371)
                        value_372 = _Cell(value_371)
                        _roots.operands[-1].append(value_372)
                        value_373 = _Cell("prototype")
                        _roots.operands[-1].append(value_373)
                        value_374 = local_t2p_l13722_707a520d6a_341.get()
                        _roots.operands[-1].append(value_374)
                        value_375 = _storage._copy_37f69ecb266d05(value_374, False)
                        _roots.operands[-1].append(value_375)
                        value_376 = _Cell(value_375)
                        _roots.operands[-1].append(value_376)
                        value_377 = _Cell(False)
                        _roots.operands[-1].append(value_377)
                        value_378 = _Cell(False)
                        _roots.operands[-1].append(value_378)
                        value_379 = _Cell(False)
                        _roots.operands[-1].append(value_379)
                        value_380 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_372, value_373, value_376, value_377, value_378, value_379)
                else:
                    pass
            with _roots.heap.statement_context:
                value_381 = local_t2p_l13722_707a520d6a_341.get()
                _roots.operands[-1].append(value_381)
                value_382 = _storage._copy_37f69ecb266d05(value_381, False)
                _roots.operands[-1].append(value_382)
                value_383 = _Cell(value_382)
                _roots.operands[-1].append(value_383)
                value_384 = _Cell("constructor")
                _roots.operands[-1].append(value_384)
                value_385 = local_t2p_l13723_d77632ae2e_365.get()
                _roots.operands[-1].append(value_385)
                value_386 = _storage._copy_37f69ecb266d05(value_385, False)
                _roots.operands[-1].append(value_386)
                value_387 = _Cell(value_386)
                _roots.operands[-1].append(value_387)
                value_388 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_383, value_384, value_387)
            try:
                value_389 = None
                try:
                    value_391 = local_t2p_l13719_4aa95c4d8c_206.get()
                    if value_391 is None:
                        raise PortableFault(1, None)
                    value_392 = value_391.get()
                    value_390 = value_392
                except PortableFault as value_393:
                    value_389 = value_393
                    value_390 = None
                value_394 = local_t2p_l13723_d77632ae2e_365.get()
                value_395 = _storage._copy_37f69ecb266d05(value_394, False)
                if value_389 is not None:
                    raise value_389
                value_390._cell(2).value = _storage._store_37f69ecb266d05(value_390._cell(2).value, value_395)
            finally:
                _roots.heap.poll()
            try:
                value_396 = local_t2p_l13719_4aa95c4d8c_206.get()
                _roots.operands[0].append(value_396)
                return value_396
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ts_jsElectronMainSt_1c029e5f61(state, local_t2p_l13724_b5b46017d9_0, local_t2p_l13725_065665905d_1):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainSt_1c029e5f61"
    with state._heap.frame(state, (local_t2p_l13724_b5b46017d9_0, local_t2p_l13725_065665905d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13724_b5b46017d9_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l13725_065665905d_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_13_f1fa4c9bb8(state, capture0)
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_13_f1fa4c9bb8, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_13_f1fa4c9bb8), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_main_ts_jsWithElectronMa_1e789cf3c8(state, value_4, value_11)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ts_jsElectronMainAt_5ec9a9ed58(state, local_t2p_l13726_5c57cb0281_0, local_t2p_l13727_6138be4ffb_1, local_t2p_l13728_80d2846003_2) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainAt_5ec9a9ed58"
    with state._heap.frame(state, (local_t2p_l13726_5c57cb0281_0, local_t2p_l13727_6138be4ffb_1, local_t2p_l13728_80d2846003_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13727_6138be4ffb_1.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[8].get() if value_5._addressed & (1 << 8) else value_5._fields[8])
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l13728_80d2846003_2.get()
                _roots.operands[-1].append(value_8)
                value_9 = _roots.keep(value_7.capacity)
                try:
                    value_7.cells.append(_Cell(value_8))
                    value_10 = _roots.keep(len(value_7.cells))
                    value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
                    if value_7.capacity != value_9:
                        value_7.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_f0d10bb285 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainIn_f0d10bb285(state, local_t2p_l13729_b88eaf5b5f_0, local_t2p_l13730_116fad15ce_1, local_t2p_l13731_16b5ee27eb_2, local_t2p_l13732_49f4c8e5e3_3) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainIn_f0d10bb285"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_f0d10bb285, unit_c790a5ee1f15
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_f0d10bb285:
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_f0d10bb285 = True
    with state._heap.frame(state, (local_t2p_l13729_b88eaf5b5f_0, local_t2p_l13730_116fad15ce_1, local_t2p_l13731_16b5ee27eb_2, local_t2p_l13732_49f4c8e5e3_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13729_b88eaf5b5f_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l13731_16b5ee27eb_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l13732_49f4c8e5e3_3.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l13730_116fad15ce_1.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l13730_116fad15ce_1.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2(state, value_8, value_10, value_12, value_17, value_22)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_ff725ae005 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainCl_ff725ae005(state, local_t2p_l13733_fc17ca0b66_0, local_t2p_l13734_b052420f1d_1) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainCl_ff725ae005"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_ff725ae005, unit_232313f05355, unit_583df7cec974
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_ff725ae005:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_ff725ae005 = True
    with state._heap.frame(state, (local_t2p_l13733_fc17ca0b66_0, local_t2p_l13734_b052420f1d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13734_b052420f1d_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
                if value_5:
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l13734_b052420f1d_1.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                if value_6 is not None:
                    raise value_6
                value_7._cell(4).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_11 = local_t2p_l13733_fc17ca0b66_0.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[22].get() if value_12._addressed & (1 << 22) else value_12._fields[22])
                _roots.operands[-1].append(value_13)
                value_14 = _storage._read_tag_d3a5a68f08cd9b(value_13, _roots.operands[-1])
                value_15 = value_14 == 1
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = _roots.keep(None)
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    value_18 = local_t2p_l13733_fc17ca0b66_0.get()
                                    _roots.operands[-1].append(value_18)
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    _roots.operands[-1].append(value_19)
                                    value_20 = (value_19._fields[22].get() if value_19._addressed & (1 << 22) else value_19._fields[22])
                                    _roots.operands[-1].append(value_20)
                                    value_21 = _storage._copy_d3a5a68f08cd9b(value_20, False)
                                    _roots.operands[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _roots.operands[-1].append(value_22)
                                    value_23 = local_t2p_l13734_b052420f1d_1.get()
                                    _roots.operands[-1].append(value_23)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _roots.operands[-1].append(value_24)
                                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                                    _roots.operands[-1].append(value_25)
                                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                    _roots.operands[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _roots.operands[-1].append(value_27)
                                    value_28 = _Cell("closed")
                                    _roots.operands[-1].append(value_28)
                                    value_29 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269(state, value_22, value_27, value_28)
                            except _Thrown as value_17:
                                raise
                        except BaseException as value_17:
                            value_16 = value_17
                        if not isinstance(value_16, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_16):
                                    with _roots.heap.statement_context:
                                        value_30 = local_t2p_l13733_fc17ca0b66_0.get()
                                        _roots.operands[-1].append(value_30)
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        _roots.operands[-1].append(value_31)
                                        value_32 = (value_31._fields[22].get() if value_31._addressed & (1 << 22) else value_31._fields[22])
                                        _roots.operands[-1].append(value_32)
                                        value_33 = _storage._copy_d3a5a68f08cd9b(value_32, False)
                                        _roots.operands[-1].append(value_33)
                                        value_34 = _Cell(value_33)
                                        _roots.operands[-1].append(value_34)
                                        value_35 = local_t2p_l13734_b052420f1d_1.get()
                                        _roots.operands[-1].append(value_35)
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _roots.operands[-1].append(value_36)
                                        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                        _roots.operands[-1].append(value_37)
                                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                        _roots.operands[-1].append(value_38)
                                        value_39 = _Cell(value_38)
                                        _roots.operands[-1].append(value_39)
                                        value_40 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_e21e0aa7ae(state, value_34, value_39)
                                    with _roots.heap.statement_context:
                                        def value_41():
                                            try:
                                                local_t2p_l13735_6b8de23312_41 = 0.0
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_43 = local_t2p_l13735_6b8de23312_41
                                                        value_44 = local_t2p_l13733_fc17ca0b66_0.get()
                                                        if value_44 is None:
                                                            raise PortableFault(1, None)
                                                        value_45 = value_44.get()
                                                        value_46 = (value_45._fields[8].get() if value_45._addressed & (1 << 8) else value_45._fields[8])
                                                        if value_46 is None:
                                                            raise PortableFault(1, None)
                                                        value_47 = value_46.get()
                                                        value_48 = len(value_47.cells)
                                                        value_49 = int(value_48) & ((1 << 64) - 1)
                                                        value_50 = float(value_49)
                                                        value_51 = value_43 < value_50
                                                        value_52 = value_51
                                                    finally:
                                                        _roots.heap.poll()
                                                    if not value_52:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_53 = local_t2p_l13733_fc17ca0b66_0.get()
                                                            _roots.operands[-1].append(value_53)
                                                            if value_53 is None:
                                                                raise PortableFault(1, None)
                                                            value_54 = value_53.get()
                                                            _roots.operands[-1].append(value_54)
                                                            value_55 = (value_54._fields[8].get() if value_54._addressed & (1 << 8) else value_54._fields[8])
                                                            _roots.operands[-1].append(value_55)
                                                            if value_55 is None:
                                                                raise PortableFault(1, None)
                                                            value_56 = value_55.get()
                                                            _roots.operands[-1].append(value_56)
                                                            value_57 = local_t2p_l13735_6b8de23312_41
                                                            value_58 = _roots.keep(value_57)
                                                            if math.isnan(value_58):
                                                                value_58 = 0
                                                            elif math.isinf(value_58):
                                                                value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                                            else:
                                                                value_58 = int(value_58)
                                                            value_59 = int(value_58) & ((1 << 64) - 1)
                                                            if value_59 < 0 or value_59 >= len(value_56.cells):
                                                                raise PortableFault(1, None)
                                                            value_60 = value_56.cells[value_59].get()
                                                            _roots.operands[-1].append(value_60)
                                                            if value_60 is None:
                                                                raise PortableFault(1, None)
                                                            value_61 = value_60.get()
                                                            _roots.operands[-1].append(value_61)
                                                            value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                                            _roots.operands[-1].append(value_62)
                                                            value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                                            _roots.operands[-1].append(value_63)
                                                            value_64 = _Cell(value_63)
                                                            _roots.operands[-1].append(value_64)
                                                            value_65 = local_t2p_l13734_b052420f1d_1.get()
                                                            _roots.operands[-1].append(value_65)
                                                            if value_65 is None:
                                                                raise PortableFault(1, None)
                                                            value_66 = value_65.get()
                                                            _roots.operands[-1].append(value_66)
                                                            value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                                                            _roots.operands[-1].append(value_67)
                                                            value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                                                            _roots.operands[-1].append(value_68)
                                                            value_69 = _Cell(value_68)
                                                            _roots.operands[-1].append(value_69)
                                                            value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_64, value_69)
                                                            if value_70:
                                                                with _roots.heap.statement_context:
                                                                    try:
                                                                        value_71 = local_t2p_l13735_6b8de23312_41
                                                                        local_t2p_l13736_39dfc4ecbb_71 = value_71
                                                                    finally:
                                                                        _roots.heap.poll()
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_73 = local_t2p_l13736_39dfc4ecbb_71
                                                                                value_74 = value_73 + 1.0
                                                                                value_75 = local_t2p_l13733_fc17ca0b66_0.get()
                                                                                if value_75 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_76 = value_75.get()
                                                                                value_77 = (value_76._fields[8].get() if value_76._addressed & (1 << 8) else value_76._fields[8])
                                                                                if value_77 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_78 = value_77.get()
                                                                                value_79 = len(value_78.cells)
                                                                                value_80 = int(value_79) & ((1 << 64) - 1)
                                                                                value_81 = float(value_80)
                                                                                value_82 = value_74 < value_81
                                                                                value_83 = value_82
                                                                            finally:
                                                                                _roots.heap.poll()
                                                                            if not value_83:
                                                                                break
                                                                            try:
                                                                                try:
                                                                                    value_84 = None
                                                                                    try:
                                                                                        value_86 = local_t2p_l13733_fc17ca0b66_0.get()
                                                                                        if value_86 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_87 = value_86.get()
                                                                                        value_88 = (value_87._fields[8].get() if value_87._addressed & (1 << 8) else value_87._fields[8])
                                                                                        if value_88 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_89 = value_88.get()
                                                                                        value_85 = value_89
                                                                                    except PortableFault as value_90:
                                                                                        value_84 = value_90
                                                                                        value_85 = None
                                                                                    value_91 = local_t2p_l13736_39dfc4ecbb_71
                                                                                    value_92 = value_91
                                                                                    if math.isnan(value_92):
                                                                                        value_92 = 0
                                                                                    elif math.isinf(value_92):
                                                                                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                                                                    else:
                                                                                        value_92 = int(value_92)
                                                                                    value_93 = int(value_92) & ((1 << 64) - 1)
                                                                                    value_94 = local_t2p_l13733_fc17ca0b66_0.get()
                                                                                    if value_94 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_95 = value_94.get()
                                                                                    value_96 = (value_95._fields[8].get() if value_95._addressed & (1 << 8) else value_95._fields[8])
                                                                                    if value_96 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_97 = value_96.get()
                                                                                    value_98 = local_t2p_l13736_39dfc4ecbb_71
                                                                                    value_99 = value_98 + 1.0
                                                                                    value_100 = value_99
                                                                                    if math.isnan(value_100):
                                                                                        value_100 = 0
                                                                                    elif math.isinf(value_100):
                                                                                        value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                                                                                    else:
                                                                                        value_100 = int(value_100)
                                                                                    value_101 = int(value_100) & ((1 << 64) - 1)
                                                                                    if value_101 < 0 or value_101 >= len(value_97.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_102 = value_97.cells[value_101].get()
                                                                                    if value_84 is not None:
                                                                                        raise value_84
                                                                                    if value_93 < 0 or value_93 >= len(value_85.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_85.cells[value_93].value = value_102
                                                                                finally:
                                                                                    _roots.heap.poll()
                                                                            except _Continue:
                                                                                pass
                                                                            except _Break:
                                                                                break
                                                                            try:
                                                                                try:
                                                                                    value_103 = local_t2p_l13736_39dfc4ecbb_71
                                                                                    value_104 = value_103 + 1.0
                                                                                    local_t2p_l13736_39dfc4ecbb_71 = value_104
                                                                                finally:
                                                                                    _roots.heap.poll()
                                                                            except _Continue:
                                                                                continue
                                                                            except _Break:
                                                                                break
                                                                with _roots.heap.statement_context:
                                                                    value_105 = local_t2p_l13733_fc17ca0b66_0.get()
                                                                    _roots.operands[-1].append(value_105)
                                                                    if value_105 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_106 = value_105.get()
                                                                    _roots.operands[-1].append(value_106)
                                                                    value_107 = (value_106._fields[8].get() if value_106._addressed & (1 << 8) else value_106._fields[8])
                                                                    _roots.operands[-1].append(value_107)
                                                                    if value_107 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_108 = value_107.get()
                                                                    _roots.operands[-1].append(value_108)
                                                                    value_109 = _roots.keep(len(value_108.cells))
                                                                    value_110 = int(value_109) & ((1 << 64) - 1)
                                                                    value_111 = value_110 > 0
                                                                    if value_111:
                                                                        with _roots.heap.statement_context:
                                                                            value_112 = local_t2p_l13733_fc17ca0b66_0.get()
                                                                            _roots.operands[-1].append(value_112)
                                                                            if value_112 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_113 = value_112.get()
                                                                            _roots.operands[-1].append(value_113)
                                                                            value_114 = (value_113._fields[8].get() if value_113._addressed & (1 << 8) else value_113._fields[8])
                                                                            _roots.operands[-1].append(value_114)
                                                                            value_115 = local_t2p_l13733_fc17ca0b66_0.get()
                                                                            _roots.operands[-1].append(value_115)
                                                                            if value_115 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_116 = value_115.get()
                                                                            _roots.operands[-1].append(value_116)
                                                                            value_117 = (value_116._fields[8].get() if value_116._addressed & (1 << 8) else value_116._fields[8])
                                                                            _roots.operands[-1].append(value_117)
                                                                            if value_117 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_118 = value_117.get()
                                                                            _roots.operands[-1].append(value_118)
                                                                            value_119 = _roots.keep(len(value_118.cells))
                                                                            value_120 = int(value_119) & ((1 << 64) - 1)
                                                                            value_121 = value_120 - 1
                                                                            value_122 = int(value_121) & ((1 << 64) - 1)
                                                                            if value_114 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_123 = value_114.get()
                                                                            _roots.operands[-1].append(value_123)
                                                                            if value_122 < 0 or value_122 > len(value_123.cells):
                                                                                raise PortableFault(1, None)
                                                                            for value_124 in value_123.cells[value_122:]:
                                                                                value_124.clear()
                                                                            del value_123.cells[value_122:]
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_125 = local_t2p_l13735_6b8de23312_41
                                                            value_126 = value_125 + 1.0
                                                            local_t2p_l13735_6b8de23312_41 = value_126
                                                        finally:
                                                            _roots.heap.poll()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_41()
                            except BaseException as value_17:
                                value_16 = value_17
                        if value_16 is not None:
                            raise value_16
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_127 = local_t2p_l13733_fc17ca0b66_0.get()
                _roots.operands[-1].append(value_127)
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127.get()
                _roots.operands[-1].append(value_128)
                value_129 = (value_128._fields[5].get() if value_128._addressed & (1 << 5) else value_128._fields[5])
                _roots.operands[-1].append(value_129)
                if value_129 is None:
                    raise PortableFault(1, None)
                value_130 = value_129.get()
                _roots.operands[-1].append(value_130)
                value_131 = (value_130._fields[0].get() if value_130._addressed & (1 << 0) else value_130._fields[0])
                _roots.operands[-1].append(value_131)
                value_132 = local_t2p_l13734_b052420f1d_1.get()
                _roots.operands[-1].append(value_132)
                value_133 = _Cell(value_132)
                _roots.operands[-1].append(value_133)
                def value_134(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_14_27a49273bf(state, capture0)
                    def clone():
                        value_135 = capture0.get()
                        value_136 = _Cell(value_135)
                        return value_134(value_136)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_27a49273bf, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_27a49273bf), (state, capture0,))
                value_137 = _roots.keep(value_134(value_133))
                if value_131 is None:
                    raise PortableFault(1, None)
                value_138 = value_131.invoke(value_137)
                _roots.operands[-1].append(value_138)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_be5f3c692f = False
def fn_t2p_rt_electron_main_ts_jsElectronMainFu_be5f3c692f(state, local_t2p_l13737_908e8a89fa_0, local_t2p_l13738_590915eb82_1, local_t2p_l13739_00ac707e6c_2) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainFu_be5f3c692f"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_be5f3c692f, unit_583df7cec974
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_be5f3c692f:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_be5f3c692f = True
    with state._heap.frame(state, (local_t2p_l13737_908e8a89fa_0, local_t2p_l13738_590915eb82_1, local_t2p_l13739_00ac707e6c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13737_908e8a89fa_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[23].get() if value_5._addressed & (1 << 23) else value_5._fields[23])
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l13738_590915eb82_1.get()
                    _roots.operands[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
                    value_11 = _roots.keep(not (value_10))
                    value_7 = value_11
                if value_7:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l13737_908e8a89fa_0.get()
                        _roots.operands[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = (value_13._fields[22].get() if value_13._addressed & (1 << 22) else value_13._fields[22])
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_d3a5a68f08cd9b(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l13738_590915eb82_1.get()
                        _roots.operands[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l13739_00ac707e6c_2.get()
                        if value_22:
                            value_23 = "enter-full-screen"
                        else:
                            value_23 = "leave-full-screen"
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269(state, value_16, value_21, value_24)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainRe_46f0bcd694 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainRe_46f0bcd694(state, local_t2p_l13740_a113b2caa1_0) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainRe_46f0bcd694"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainRe_46f0bcd694, unit_0b3ca18efdac, unit_3d3b7cf4586c, unit_3eb77e304436, unit_4af26af0e95d, unit_583df7cec974, unit_6cd19567df97, unit_7b538c3c2577, unit_8a4da01f0481, unit_94fcf8ebe408, unit_99ce90b43d1a, unit_a2eb108baab0, unit_c790a5ee1f15, unit_d31aac0c3202
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainRe_46f0bcd694:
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
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainRe_46f0bcd694 = True
    with state._heap.frame(state, (local_t2p_l13740_a113b2caa1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[23].get() if value_3._addressed & (1 << 23) else value_3._fields[23])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l13740_a113b2caa1_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                if value_6 is not None:
                    raise value_6
                value_7._cell(23).value = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_11 = _roots.keep(None)
                try:
                    value_13 = local_t2p_l13740_a113b2caa1_0.get()
                    _roots.operands[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _roots.operands[-1].append(value_14)
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                with _roots.heap.scope_context:
                    try:
                        value_16 = _Vector([], 0)
                        local_t2p_l13741_e373b7e407_16 = _roots.bind(_Cell(value_16))
                    finally:
                        _roots.heap.poll()
                    value_18 = _roots.keep(local_t2p_l13741_e373b7e407_16)
                    value_19 = _roots.keep(value_18)
                if value_11 is not None:
                    raise value_11
                value_12._cell(8).value = value_19
            with _roots.heap.statement_context:
                value_20 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[19].get() if value_21._addressed & (1 << 19) else value_21._fields[19])
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_a2eb108baab0.fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_dbafe8c7d4(state, value_23)
                _roots.operands[-1].append(value_24)
                local_t2p_l13742_5d220db2c6_24 = _roots.bind(_Cell(value_24))
            with _roots.heap.statement_context:
                value_26 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _roots.operands[-1].append(value_27)
                value_28 = (value_27._fields[18].get() if value_27._addressed & (1 << 18) else value_27._fields[18])
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_49a5e03ff7(state, value_29)
                _roots.operands[-1].append(value_30)
                local_t2p_l13743_ad3935161c_30 = _roots.bind(_Cell(value_30))
            with _roots.heap.statement_context:
                value_32 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _roots.operands[-1].append(value_33)
                value_34 = (value_33._fields[17].get() if value_33._addressed & (1 << 17) else value_33._fields[17])
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_6cd19567df97.fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b(state, value_35)
                _roots.operands[-1].append(value_36)
                local_t2p_l13744_fec288533a_36 = _roots.bind(_Cell(value_36))
            with _roots.heap.statement_context:
                value_38 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _roots.operands[-1].append(value_39)
                value_40 = (value_39._fields[20].get() if value_39._addressed & (1 << 20) else value_39._fields[20])
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_0b3ca18efdac.fn_t2p_rt_electron_theme_ts_jsElectronTheme_b769d004e5(state, value_41)
                _roots.operands[-1].append(value_42)
                local_t2p_l13745_23b709b071_42 = _roots.bind(_Cell(value_42))
            with _roots.heap.statement_context:
                value_44 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _roots.operands[-1].append(value_45)
                value_46 = (value_45._fields[12].get() if value_45._addressed & (1 << 12) else value_45._fields[12])
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_3d3b7cf4586c.fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef(state, value_47)
                _roots.operands[-1].append(value_48)
                local_t2p_l13746_88870b2f71_48 = _roots.bind(_Cell(value_48))
            with _roots.heap.statement_context:
                value_50 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_50)
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _roots.operands[-1].append(value_51)
                value_52 = (value_51._fields[13].get() if value_51._addressed & (1 << 13) else value_51._fields[13])
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_3eb77e304436.fn_t2p_rt_electron_media_preferences_ts_jsM_8b5a0fc3ca(state, value_53)
                _roots.operands[-1].append(value_54)
                local_t2p_l13747_efd7b00053_54 = _roots.bind(_Cell(value_54))
            with _roots.heap.statement_context:
                value_56 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _roots.operands[-1].append(value_57)
                value_58 = (value_57._fields[11].get() if value_57._addressed & (1 << 11) else value_57._fields[11])
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_d31aac0c3202.fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0(state, value_59)
                _roots.operands[-1].append(value_60)
                local_t2p_l13748_db5fdc7e44_60 = _roots.bind(_Cell(value_60))
            with _roots.heap.statement_context:
                value_62 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _roots.operands[-1].append(value_63)
                value_64 = (value_63._fields[14].get() if value_63._addressed & (1 << 14) else value_63._fields[14])
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_4af26af0e95d.fn_t2p_rt_electron_shell_ts_jsElectronShell_eb294747f4(state, value_65)
                _roots.operands[-1].append(value_66)
                local_t2p_l13749_ed239c1e29_66 = _roots.bind(_Cell(value_66))
            with _roots.heap.statement_context:
                value_68 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _roots.operands[-1].append(value_69)
                value_70 = (value_69._fields[22].get() if value_69._addressed & (1 << 22) else value_69._fields[22])
                _roots.operands[-1].append(value_70)
                value_71 = _storage._copy_d3a5a68f08cd9b(value_70, False)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_ea18daa1e5(state, value_72)
                _roots.operands[-1].append(value_73)
                local_t2p_l13750_ecf8197970_73 = _roots.bind(_Cell(value_73))
            with _roots.heap.statement_context:
                value_75 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _roots.operands[-1].append(value_76)
                value_77 = (value_76._fields[6].get() if value_76._addressed & (1 << 6) else value_76._fields[6])
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMainRet_8e18163d79(state, value_78)
            with _roots.heap.statement_context:
                value_80 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _roots.operands[-1].append(value_81)
                value_82 = (value_81._fields[9].get() if value_81._addressed & (1 << 9) else value_81._fields[9])
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = unit_99ce90b43d1a.fn_t2p_rt_electron_clipboard_ts_jsElectronC_0dcbf53233(state, value_83)
            with _roots.heap.statement_context:
                value_85 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_85)
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _roots.operands[-1].append(value_86)
                value_87 = (value_86._fields[10].get() if value_86._addressed & (1 << 10) else value_86._fields[10])
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = unit_7b538c3c2577.fn_t2p_rt_electron_dialog_ts_jsElectronDial_2bb13bbb8b(state, value_88)
            with _roots.heap.statement_context:
                value_90 = local_t2p_l13740_a113b2caa1_0.get()
                _roots.operands[-1].append(value_90)
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90.get()
                _roots.operands[-1].append(value_91)
                value_92 = (value_91._fields[16].get() if value_91._addressed & (1 << 16) else value_91._fields[16])
                _roots.operands[-1].append(value_92)
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b(state, value_93)
            with _roots.heap.statement_context:
                value_95 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_97 = local_t2p_l13742_5d220db2c6_24.get()
                            _roots.operands[-1].append(value_97)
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
                            with _roots.heap.statement_context:
                                value_99 = _roots.keep(None)
                                try:
                                    try:
                                        def value_101():
                                            with _roots.heap.statement_context:
                                                value_102 = local_t2p_l13743_ad3935161c_30.get()
                                                _roots.operands[-1].append(value_102)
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
                                                with _roots.heap.statement_context:
                                                    value_105 = _roots.keep(None)
                                                    try:
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_107 = local_t2p_l13744_fec288533a_36.get()
                                                                _roots.operands[-1].append(value_107)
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
                                                                with _roots.heap.statement_context:
                                                                    value_109 = _roots.keep(None)
                                                                    try:
                                                                        try:
                                                                            with _roots.heap.statement_context:
                                                                                value_111 = local_t2p_l13745_23b709b071_42.get()
                                                                                _roots.operands[-1].append(value_111)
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
                                                                                with _roots.heap.statement_context:
                                                                                    value_113 = _roots.keep(None)
                                                                                    try:
                                                                                        try:
                                                                                            def value_115():
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_116 = local_t2p_l13746_88870b2f71_48.get()
                                                                                                    _roots.operands[-1].append(value_116)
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
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_119 = _roots.keep(None)
                                                                                                        try:
                                                                                                            try:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_121 = local_t2p_l13747_efd7b00053_54.get()
                                                                                                                    _roots.operands[-1].append(value_121)
                                                                                                                    if value_121 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_122 = value_121.invoke()
                                                                                                            except _Thrown as value_120:
                                                                                                                raise
                                                                                                        except BaseException as value_120:
                                                                                                            value_119 = value_120
                                                                                                        if not isinstance(value_119, (_Exit, _Abort)):
                                                                                                            try:
                                                                                                                with _Unwinding(state, value_119):
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_123 = _roots.keep(None)
                                                                                                                        try:
                                                                                                                            try:
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_125 = local_t2p_l13748_db5fdc7e44_60.get()
                                                                                                                                    _roots.operands[-1].append(value_125)
                                                                                                                                    if value_125 is None:
                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                    value_126 = value_125.invoke()
                                                                                                                            except _Thrown as value_124:
                                                                                                                                raise
                                                                                                                        except BaseException as value_124:
                                                                                                                            value_123 = value_124
                                                                                                                        if not isinstance(value_123, (_Exit, _Abort)):
                                                                                                                            try:
                                                                                                                                with _Unwinding(state, value_123):
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_127 = _roots.keep(None)
                                                                                                                                        try:
                                                                                                                                            try:
                                                                                                                                                def value_129():
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        value_130 = local_t2p_l13749_ed239c1e29_66.get()
                                                                                                                                                        _roots.operands[-1].append(value_130)
                                                                                                                                                        if value_130 is None:
                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                        value_131 = value_130.invoke()
                                                                                                                                                value_129()
                                                                                                                                            except _Thrown as value_128:
                                                                                                                                                raise
                                                                                                                                        except BaseException as value_128:
                                                                                                                                            value_127 = value_128
                                                                                                                                        if not isinstance(value_127, (_Exit, _Abort)):
                                                                                                                                            try:
                                                                                                                                                with _Unwinding(state, value_127):
                                                                                                                                                    def value_132():
                                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                                            value_133 = local_t2p_l13750_ecf8197970_73.get()
                                                                                                                                                            _roots.operands[-1].append(value_133)
                                                                                                                                                            if value_133 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_134 = value_133.invoke()
                                                                                                                                                    value_132()
                                                                                                                                            except BaseException as value_128:
                                                                                                                                                value_127 = value_128
                                                                                                                                        if value_127 is not None:
                                                                                                                                            raise value_127
                                                                                                                            except BaseException as value_124:
                                                                                                                                value_123 = value_124
                                                                                                                        if value_123 is not None:
                                                                                                                            raise value_123
                                                                                                            except BaseException as value_120:
                                                                                                                value_119 = value_120
                                                                                                        if value_119 is not None:
                                                                                                            raise value_119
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ts_t2p_static_fn_38_25a45745ba(state, local_t2p_l13751_4545cb14fd_0, local_t2p_l13752_ab2111313e_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_38_25a45745ba"
    with state._heap.frame(state, (local_t2p_l13751_4545cb14fd_0, local_t2p_l13752_ab2111313e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13751_4545cb14fd_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l13752_ab2111313e_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_main_ts_jsWithElectronMa_1e789cf3c8(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_38_247858274e = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_38_247858274e(state, local_t2p_l13753_cc98775fa7_0, local_t2p_l13754_0c2b68837d_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_38_247858274e"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_38_247858274e, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_38_247858274e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_38_247858274e = True
    with state._heap.frame(state, (local_t2p_l13753_cc98775fa7_0, local_t2p_l13754_0c2b68837d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13753_cc98775fa7_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        def value_5(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_electron_main_ts_t2p_static_fn_38_25a45745ba(state, capture0, _Cell(argument1))
                            def clone():
                                value_6 = capture0.get()
                                value_7 = _Cell(value_6)
                                return value_5(value_7)
                            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_38_25a45745ba, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_38_25a45745ba), (state, capture0,))
                        value_8 = _roots.keep(value_5(value_4))
                        value_9 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c(value_8))
                        local_t2p_l13755_8bc69bbd77_9 = _roots.bind(_Cell(value_9))
                    value_11 = _roots.keep(local_t2p_l13755_8bc69bbd77_9)
                    value_12 = _roots.keep(value_11)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e(state, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l13756_a1bee2a363_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_18 = local_t2p_l13754_0c2b68837d_1.get()
                            _roots.operands[-1].append(value_18)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.invoke()
                            _roots.operands[-1].append(value_19)
                            raise _Return(value_19)
                    except _Thrown as value_17:
                        raise
                except BaseException as value_17:
                    value_16 = value_17
                if not isinstance(value_16, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_16):
                            with _roots.heap.statement_context:
                                value_20 = local_t2p_l13756_a1bee2a363_14.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e(state, value_21)
                                _roots.operands[-1].append(value_22)
                    except BaseException as value_17:
                        value_16 = value_17
                if value_16 is not None:
                    raise value_16
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ts_t2p_static_fn_76_56ee637fe9(state, local_t2p_l13757_d2bb4a4a35_0, local_t2p_l13758_1bee5820ab_1, local_t2p_l13759_e4628a36dd_2) -> bool:
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_76_56ee637fe9"
    with state._heap.frame(state, (local_t2p_l13757_d2bb4a4a35_0, local_t2p_l13758_1bee5820ab_1, local_t2p_l13759_e4628a36dd_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13759_e4628a36dd_2.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l13757_d2bb4a4a35_0.get()
                    _roots.operands[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = (value_9._fields[7].get() if value_9._addressed & (1 << 7) else value_9._fields[7])
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                    _roots.operands[-1].append(value_12)
                    value_13 = local_t2p_l13758_1bee5820ab_1.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                    _roots.operands[-1].append(value_14)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_15 = value_12.invoke(value_14)
                    value_7 = value_15
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_77_0ea3e971e3 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_77_0ea3e971e3(state, local_t2p_l13760_fbd08dee90_0, local_t2p_l13761_f82254339c_1, local_t2p_l13762_146806a83b_2, local_t2p_l13763_5c2da744d7_3):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_77_0ea3e971e3"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_77_0ea3e971e3, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_77_0ea3e971e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_77_0ea3e971e3 = True
    with state._heap.frame(state, (local_t2p_l13760_fbd08dee90_0, local_t2p_l13761_f82254339c_1, local_t2p_l13762_146806a83b_2, local_t2p_l13763_5c2da744d7_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13762_146806a83b_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l13760_fbd08dee90_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_7, value_10)
                value_12 = _roots.keep(not (value_11))
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l13763_5c2da744d7_3.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(0.0)
                    _roots.operands[-1].append(value_16)
                    value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = _Cell("event")
                    _roots.operands[-1].append(value_19)
                    value_20 = fn_t2p_rt_electron_main_ts_text_6256____02a787bac8(state, value_18, value_19)
                    value_21 = value_20 != "closed"
                    value_13 = value_21
                value_22 = value_13
                if not value_13:
                    value_23 = local_t2p_l13763_5c2da744d7_3.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(1.0)
                    _roots.operands[-1].append(value_25)
                    value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_24, value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_27)
                    value_29 = _roots.keep(not (value_28))
                    value_22 = value_29
                if value_22:
                    with _roots.heap.statement_context:
                        value_30 = _Cell("t2p: BrowserWindow event selection needs its original protocol")
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_30)
                        _roots.operands[-1].append(value_31)
                        _roots.operands[0].append(value_31)
                        return value_31
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l13761_f82254339c_1.get()
                _roots.operands[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _roots.operands[-1].append(value_33)
                value_34 = (value_33._fields[5].get() if value_33._addressed & (1 << 5) else value_33._fields[5])
                _roots.operands[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l13763_5c2da744d7_3.get()
                _roots.operands[-1].append(value_36)
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _roots.operands[-1].append(value_37)
                value_38 = _roots.keep(1.0)
                if math.isnan(value_38):
                    value_38 = 0
                elif math.isinf(value_38):
                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                else:
                    value_38 = int(value_38)
                value_39 = int(value_38) & ((1 << 64) - 1)
                if value_39 < 0 or value_39 >= len(value_37.cells):
                    raise PortableFault(1, None)
                value_40 = value_37.cells[value_39].get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _roots.operands[-1].append(value_41)
                value_42 = _roots.keep(value_35.capacity)
                try:
                    value_35.cells.append(_Cell(value_41))
                    value_43 = _roots.keep(len(value_35.cells))
                    value_35.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                    if value_35.capacity != value_42:
                        value_35.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_44 = local_t2p_l13760_fbd08dee90_0.get()
                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                _roots.operands[0].append(value_45)
                return value_45
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_80_481466b6db = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_80_481466b6db(state, local_t2p_l13764_6e25fad207_0, local_t2p_l13765_24caed1e89_1, local_t2p_l13766_61e3f90312_2, local_t2p_l13767_6538c51907_3, local_t2p_l13768_0490bb9f18_4):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_80_481466b6db"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_80_481466b6db, unit_232313f05355, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_80_481466b6db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_80_481466b6db = True
    with state._heap.frame(state, (local_t2p_l13764_6e25fad207_0, local_t2p_l13765_24caed1e89_1, local_t2p_l13766_61e3f90312_2, local_t2p_l13767_6538c51907_3, local_t2p_l13768_0490bb9f18_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l13767_6538c51907_3.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l13766_61e3f90312_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_8, value_11)
                value_13 = _roots.keep(not (value_12))
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l13768_0490bb9f18_4.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _roots.keep(len(value_16.cells))
                    value_18 = int(value_17) & ((1 << 64) - 1)
                    value_19 = float(value_18)
                    value_20 = value_19 != 1.0
                    value_14 = value_20
                if value_14:
                    with _roots.heap.statement_context:
                        value_21 = _Cell("t2p: BrowserWindow.loadFile receiver/options need admission")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_21)
                        _roots.operands[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l13764_6e25fad207_0.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = (value_24._fields[7].get() if value_24._addressed & (1 << 7) else value_24._fields[7])
                _roots.operands[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _roots.operands[-1].append(value_26)
                value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l13765_24caed1e89_1.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l13768_0490bb9f18_4.get()
                _roots.operands[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _roots.operands[-1].append(value_31)
                value_32 = _roots.keep(0.0)
                if math.isnan(value_32):
                    value_32 = 0
                elif math.isinf(value_32):
                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                else:
                    value_32 = int(value_32)
                value_33 = int(value_32) & ((1 << 64) - 1)
                if value_33 < 0 or value_33 >= len(value_31.cells):
                    raise PortableFault(1, None)
                value_34 = value_31.cells[value_33].get()
                _roots.operands[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell("loadFile")
                _roots.operands[-1].append(value_37)
                value_38 = fn_t2p_rt_electron_main_ts_text_6256____02a787bac8(state, value_36, value_37)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_39 = value_27.invoke(value_29, value_38)
                _roots.operands[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_83_25b695684d = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_83_25b695684d(state, local_t2p_l13769_5f1ef56612_0, local_t2p_l13770_0fbabdf1fd_1, local_t2p_l13771_69464d719c_2, local_t2p_l13772_5d6d35ceaf_3):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_83_25b695684d"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_83_25b695684d, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_83_25b695684d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_83_25b695684d = True
    with state._heap.frame(state, (local_t2p_l13769_5f1ef56612_0, local_t2p_l13770_0fbabdf1fd_1, local_t2p_l13771_69464d719c_2, local_t2p_l13772_5d6d35ceaf_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13769_5f1ef56612_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13770_0fbabdf1fd_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_12 = value_9.invoke(value_11)
            with _roots.heap.statement_context:
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_f518a78a00 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_84_f518a78a00(state, local_t2p_l13773_29095eaf9b_0, local_t2p_l13774_17df498beb_1, local_t2p_l13775_5bb4317826_2, local_t2p_l13776_4b3db11033_3):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_84_f518a78a00"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_f518a78a00, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_f518a78a00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_f518a78a00 = True
    with state._heap.frame(state, (local_t2p_l13773_29095eaf9b_0, local_t2p_l13774_17df498beb_1, local_t2p_l13775_5bb4317826_2, local_t2p_l13776_4b3db11033_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13773_29095eaf9b_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13774_17df498beb_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_12 = value_9.invoke(value_11)
            with _roots.heap.statement_context:
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_86_510e226e1c = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_86_510e226e1c(state, local_t2p_l13777_7b62cd9b52_0, local_t2p_l13778_e4c276d921_1, local_t2p_l13779_d4e3e841be_2, local_t2p_l13780_9371ec1e38_3, local_t2p_l13781_23271083b8_4):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_86_510e226e1c"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_86_510e226e1c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_86_510e226e1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_86_510e226e1c = True
    with state._heap.frame(state, (local_t2p_l13777_7b62cd9b52_0, local_t2p_l13778_e4c276d921_1, local_t2p_l13779_d4e3e841be_2, local_t2p_l13780_9371ec1e38_3, local_t2p_l13781_23271083b8_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l13779_d4e3e841be_2.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l13777_7b62cd9b52_0.get()
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = (value_11._fields[7].get() if value_11._addressed & (1 << 7) else value_11._fields[7])
                    _roots.operands[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
                    _roots.operands[-1].append(value_14)
                    value_15 = local_t2p_l13778_e4c276d921_1.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_17 = value_14.invoke(value_16)
                    value_9 = value_17
                value_18 = _Cell(value_9)
                _roots.operands[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_18)
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_88_2b12592eb8 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_88_2b12592eb8(state, local_t2p_l13782_d5ca96c646_0, local_t2p_l13783_46be82e441_1, local_t2p_l13784_b2b1255bfa_2):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_88_2b12592eb8"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_88_2b12592eb8, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_88_2b12592eb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_88_2b12592eb8 = True
    with state._heap.frame(state, (local_t2p_l13782_d5ca96c646_0, local_t2p_l13783_46be82e441_1, local_t2p_l13784_b2b1255bfa_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13784_b2b1255bfa_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_8)
                value_10 = _roots.keep(not (value_9))
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("t2p: window open handler requires a callable")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_11)
                        _roots.operands[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
                else:
                    pass
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l13782_d5ca96c646_0.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l13784_b2b1255bfa_2.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = 0.0
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_21 < 0 or value_21 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_22 = value_19.cells[value_21].get()
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                if value_13 is not None:
                    raise value_13
                value_14._cell(7).value = _storage._store_37f69ecb266d05(value_14._cell(7).value, value_23)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_e4129882e0 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_90_e4129882e0(state, local_t2p_l13785_beb8225738_0, local_t2p_l13786_8513c0600a_1, local_t2p_l13787_8a4dca4d77_2, local_t2p_l13788_70bafe5327_3):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_90_e4129882e0"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_e4129882e0, unit_73e301235121, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_e4129882e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_e4129882e0 = True
    with state._heap.frame(state, (local_t2p_l13785_beb8225738_0, local_t2p_l13786_8513c0600a_1, local_t2p_l13787_8a4dca4d77_2, local_t2p_l13788_70bafe5327_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13788_70bafe5327_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("webContents event")
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_electron_main_ts_text_6256____02a787bac8(state, value_9, value_10)
                value_12 = value_11 != "will-navigate"
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l13788_70bafe5327_3.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(1.0)
                    _roots.operands[-1].append(value_16)
                    value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_18)
                    value_20 = _roots.keep(not (value_19))
                    value_13 = value_20
                if value_13:
                    with _roots.heap.statement_context:
                        value_21 = _Cell("t2p: WebContents event selection needs admission")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_21)
                        _roots.operands[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l13786_8513c0600a_1.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = (value_24._fields[6].get() if value_24._addressed & (1 << 6) else value_24._fields[6])
                _roots.operands[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l13788_70bafe5327_3.get()
                _roots.operands[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _roots.operands[-1].append(value_28)
                value_29 = _roots.keep(1.0)
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_31 = value_28.cells[value_30].get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _roots.keep(value_26.capacity)
                try:
                    value_26.cells.append(_Cell(value_32))
                    value_34 = _roots.keep(len(value_26.cells))
                    value_26.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                    if value_26.capacity != value_33:
                        value_26.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_35 = local_t2p_l13785_beb8225738_0.get()
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _roots.operands[0].append(value_36)
                return value_36
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ts_t2p_static_fn_11_63bc72f9e4(state, local_t2p_l13789_a85ba9c063_0):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_11_63bc72f9e4"
    with state._heap.frame(state, (local_t2p_l13789_a85ba9c063_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13789_a85ba9c063_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.invoke()
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ts_t2p_static_fn_12_21b65e288e(state, local_t2p_l13790_b9869c68b1_0, local_t2p_l13791_e9c5cc5ce0_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_12_21b65e288e"
    with state._heap.frame(state, (local_t2p_l13790_b9869c68b1_0, local_t2p_l13791_e9c5cc5ce0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13790_b9869c68b1_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l13791_e9c5cc5ce0_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_main_ts_jsWithElectronMa_1e789cf3c8(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_12_d94ad99969 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_12_d94ad99969(state, local_t2p_l13792_cc90361082_0, local_t2p_l13793_dff7196fd5_1, local_t2p_l13794_9cfbf92509_2):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_12_d94ad99969"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_12_d94ad99969, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_12_d94ad99969:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_12_d94ad99969 = True
    with state._heap.frame(state, (local_t2p_l13792_cc90361082_0, local_t2p_l13793_dff7196fd5_1, local_t2p_l13794_9cfbf92509_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13792_cc90361082_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_13_09848ed9c4 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_13_09848ed9c4(state, local_t2p_l13795_2f654122fc_0, local_t2p_l13796_e6f14c28ad_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_13_09848ed9c4"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_13_09848ed9c4, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_13_09848ed9c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_13_09848ed9c4 = True
    with state._heap.frame(state, (local_t2p_l13795_2f654122fc_0, local_t2p_l13796_e6f14c28ad_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: BrowserWindow requires construction")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_13_aafeec4eba = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_13_aafeec4eba(state, local_t2p_l13797_1899d2e72b_0, local_t2p_l13798_dedad6e088_1, local_t2p_l13799_7ffec9dad7_2):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_13_aafeec4eba"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_13_aafeec4eba, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_13_aafeec4eba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_13_aafeec4eba = True
    with state._heap.frame(state, (local_t2p_l13797_1899d2e72b_0, local_t2p_l13798_dedad6e088_1, local_t2p_l13799_7ffec9dad7_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13797_1899d2e72b_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l13799_7ffec9dad7_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(0.0)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l13798_dedad6e088_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_electron_main_ts_windowValue_6437_d76fab5bf3(state, value_5, value_10, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_13_f1fa4c9bb8 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_13_f1fa4c9bb8(state, local_t2p_l13800_b74a344647_0):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_13_f1fa4c9bb8"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_13_f1fa4c9bb8, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_13_f1fa4c9bb8:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_13_f1fa4c9bb8 = True
    with state._heap.frame(state, (local_t2p_l13800_b74a344647_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13800_b74a344647_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_3)
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13800_b74a344647_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l13800_b74a344647_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_8972484688(state, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_27a49273bf = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_27a49273bf(state, local_t2p_l13801_e7f1e00d7e_0):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_27a49273bf"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_27a49273bf, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_27a49273bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_27a49273bf = True
    with state._heap.frame(state, (local_t2p_l13801_e7f1e00d7e_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l13801_e7f1e00d7e_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                local_t2p_l13802_0eb1687414_4 = _roots.bind(_Cell(value_4))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_6 = _roots.keep(None)
                try:
                    value_8 = local_t2p_l13801_e7f1e00d7e_0.get()
                    _roots.operands[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _roots.operands[-1].append(value_9)
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l13803_65da5d14c9_11 = _roots.bind(_Cell(value_11))
                    finally:
                        _roots.heap.poll()
                    value_13 = _roots.keep(local_t2p_l13803_65da5d14c9_11)
                    value_14 = _roots.keep(value_13)
                if value_6 is not None:
                    raise value_6
                value_7._cell(5).value = value_14
            with _roots.heap.statement_context:
                try:
                    local_t2p_l13804_c3ad8fd63c_14 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_16 = local_t2p_l13804_c3ad8fd63c_14
                            value_17 = local_t2p_l13802_0eb1687414_4.get()
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_16 < value_21
                            value_23 = value_22
                        finally:
                            _roots.heap.poll()
                        if not value_23:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_24 = local_t2p_l13802_0eb1687414_4.get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l13804_c3ad8fd63c_14
                                value_27 = _roots.keep(value_26)
                                if math.isnan(value_27):
                                    value_27 = 0
                                elif math.isinf(value_27):
                                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                else:
                                    value_27 = int(value_27)
                                value_28 = int(value_27) & ((1 << 64) - 1)
                                if value_28 < 0 or value_28 >= len(value_25.cells):
                                    raise PortableFault(1, None)
                                value_29 = value_25.cells[value_28].get()
                                _roots.operands[-1].append(value_29)
                                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = local_t2p_l13801_e7f1e00d7e_0.get()
                                _roots.operands[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _roots.operands[-1].append(value_33)
                                value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                _roots.operands[-1].append(value_34)
                                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                with _roots.heap.scope_context:
                                    try:
                                        value_37 = _Vector([], 0)
                                        local_t2p_l13805_9dd9d26695_37 = _roots.bind(_Cell(value_37))
                                    finally:
                                        _roots.heap.poll()
                                    value_39 = _roots.keep(local_t2p_l13805_9dd9d26695_37)
                                    value_40 = _roots.keep(value_39)
                                value_41 = _Cell(value_40)
                                _roots.operands[-1].append(value_41)
                                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_31, value_36, value_41)
                                _roots.operands[-1].append(value_42)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_43 = local_t2p_l13804_c3ad8fd63c_14
                                value_44 = value_43 + 1.0
                                local_t2p_l13804_c3ad8fd63c_14 = value_44
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_45)
                _roots.operands[0].append(value_45)
                return value_45
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ts_active_3554___in_30157f8086(state):
    "Generated function: fn_t2p_rt_electron_main_ts_active_3554___in_30157f8086"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45844_238b4cf32e_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45844_238b4cf32e_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ts_t2p_u7432705f727_6c2163631b(state):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_u7432705f727_6c2163631b"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_electron_main_ts_active_3554___in_30157f8086(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
