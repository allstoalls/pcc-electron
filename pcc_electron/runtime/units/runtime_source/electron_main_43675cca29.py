# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_main_ts_JsMainHost_2792__f9a3f83897(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636643631363936653566373437335f73346137333464363136393665343836663733373435663332333733393332"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636643631363936653566373437335f7334613733346436313639366535373639366536343666373735663333333033323337"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636643631363936653566373437335f733461373334353663363536333734373236663665346436313639366535663333333233303338"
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
def fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba(state, local_t2p_l24761_7d91688253_0, local_t2p_l24762_ec523504a4_1):
    "Generated function: fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba"
    global _linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba, unit_978244ecfe9e, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba = True
    with state._heap.frame(state, (local_t2p_l24761_7d91688253_0, local_t2p_l24762_ec523504a4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24761_7d91688253_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[23].get() if value_4._addressed & (1 << 23) else value_4._fields[23])
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: Electron main owner is retired")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        raise _Return(value_8)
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
                value_9 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l24761_7d91688253_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = value_10.capacity
                try:
                    value_10.cells.append(_Cell(value_11))
                    value_13 = len(value_10.cells)
                    value_10.capacity = value_12 if value_13 <= value_12 else max(value_13, max(1, value_12 * 2))
                    if value_10.capacity != value_12:
                        value_10.owner = object()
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
                value_14 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l24761_7d91688253_0.get()
                            _stmt_stack[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                            _stmt_stack[-1].append(value_18)
                            value_19 = _storage._copy_722c8d56560652(value_18, False)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l24761_7d91688253_0.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l24762_ec523504a4_1.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            def value_25(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8(state, capture0, capture1)
                                def clone():
                                    value_26 = capture0.get()
                                    value_27 = _Cell(value_26)
                                    value_28 = capture1.get()
                                    value_29 = value_28.clone() if value_28 is not None else None
                                    value_30 = _Cell(value_29)
                                    return value_25(value_27, value_30)
                                return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8), (state, capture0, capture1,))
                            value_31 = _roots.keep(value_25(value_22, value_24))
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsWithIsolatedGlobal_2_9e0fde8d20(state, value_20, value_32)
                            _stmt_stack[-1].append(value_33)
                            raise _Return(value_33)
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
                    except _Thrown as value_15:
                        raise
                except BaseException as value_15:
                    value_14 = value_15
                if not isinstance(value_14, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_14):
                            _stmt_stack.append([])
                            try:
                                value_34 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = len(value_35.cells)
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                value_38 = value_37 > 0
                                if value_38:
                                    _stmt_stack.append([])
                                    try:
                                        value_39 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
                                        _stmt_stack[-1].append(value_40)
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = len(value_41.cells)
                                        value_43 = int(value_42) & ((1 << 64) - 1)
                                        value_44 = value_43 - 1
                                        value_45 = int(value_44) & ((1 << 64) - 1)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_39.get()
                                        _stmt_stack[-1].append(value_46)
                                        if value_45 < 0 or value_45 > len(value_46.cells):
                                            raise PortableFault(1, None)
                                        for value_47 in value_46.cells[value_45:]:
                                            value_47.clear()
                                        del value_46.cells[value_45:]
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
                    except BaseException as value_15:
                        value_14 = value_15
                if value_14 is not None:
                    raise value_14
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

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainPr_5676a21b75 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainPr_5676a21b75(state):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainPr_5676a21b75"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainPr_5676a21b75, unit_2c6c4e2fd794
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainPr_5676a21b75:
        from pcc_electron.runtime.units.runtime_source import electron_main_process_14eaa25968 as unit_2c6c4e2fd794
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainPr_5676a21b75 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
                _stmt_stack[-1].append(value_1)
                if value_1 is None:
                    raise PortableFault(1, None)
                value_2 = value_1.get()
                _stmt_stack[-1].append(value_2)
                value_3 = len(value_2.cells)
                value_4 = int(value_3) & ((1 << 64) - 1)
                value_5 = float(value_4)
                value_6 = value_5 == 0.0
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_2c6c4e2fd794.fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90(state)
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
            try:
                value_8 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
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
                value_18 = value_9.cells[value_17].get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364(state, local_t2p_l24763_742da0ce6e_0):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364 = True
    with state._heap.frame(state, (local_t2p_l24763_742da0ce6e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = len(value_3.cells)
                value_5 = int(value_4) & ((1 << 64) - 1)
                value_6 = float(value_5)
                value_7 = value_6 == 0.0
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: main native import requires its explicit active owner")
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
            try:
                value_10 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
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
                local_t2p_l24764_5d0a202d34_20 = value_20
                _roots.scopes[-1].append(local_t2p_l24764_5d0a202d34_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l24763_742da0ce6e_0.get()
                value_23 = value_22 == "app"
                if value_23:
                    try:
                        value_24 = local_t2p_l24764_5d0a202d34_20
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _roots.operands[0].append(value_27)
                        return value_27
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
                value_28 = local_t2p_l24763_742da0ce6e_0.get()
                value_29 = value_28 == "BrowserWindow"
                if value_29:
                    try:
                        value_30 = local_t2p_l24764_5d0a202d34_20
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _roots.operands[0].append(value_33)
                        return value_33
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
                value_34 = local_t2p_l24763_742da0ce6e_0.get()
                value_35 = value_34 == "ipcMain"
                if value_35:
                    try:
                        value_36 = local_t2p_l24764_5d0a202d34_20
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        value_38 = (value_37._fields[6].get() if value_37._addressed & (1 << 6) else value_37._fields[6])
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _roots.operands[0].append(value_41)
                        return value_41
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
                value_42 = local_t2p_l24763_742da0ce6e_0.get()
                value_43 = value_42 == "nativeTheme"
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l24764_5d0a202d34_20
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = (value_45._fields[7].get() if value_45._addressed & (1 << 7) else value_45._fields[7])
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                        value_49 = value_48 != "darwin"
                        if value_49:
                            _stmt_stack.append([])
                            try:
                                value_50 = _Cell("t2p: nativeTheme requires its selected platform profile")
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_50)
                                _stmt_stack[-1].append(value_51)
                                _roots.operands[0].append(value_51)
                                return value_51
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
                        value_52 = local_t2p_l24764_5d0a202d34_20
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        value_54 = (value_53._fields[20].get() if value_53._addressed & (1 << 20) else value_53._fields[20])
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                        value_57 = _storage._copy_722c8d56560652(value_56, False)
                        _roots.operands[0].append(value_57)
                        return value_57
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
                value_58 = local_t2p_l24763_742da0ce6e_0.get()
                value_59 = value_58 == "nativeImage"
                value_60 = value_59
                if not value_59:
                    value_61 = local_t2p_l24763_742da0ce6e_0.get()
                    value_62 = value_61 == "Tray"
                    value_60 = value_62
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l24764_5d0a202d34_20
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = (value_64._fields[7].get() if value_64._addressed & (1 << 7) else value_64._fields[7])
                        _stmt_stack[-1].append(value_65)
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                        value_68 = value_67 != "darwin"
                        if value_68:
                            _stmt_stack.append([])
                            try:
                                value_69 = _Cell("t2p: nativeImage/Tray need their selected Darwin profile")
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_69)
                                _stmt_stack[-1].append(value_70)
                                _roots.operands[0].append(value_70)
                                return value_70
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
                        value_71 = local_t2p_l24763_742da0ce6e_0.get()
                        value_72 = value_71 == "Tray"
                        if value_72:
                            value_74 = local_t2p_l24764_5d0a202d34_20
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = (value_75._fields[19].get() if value_75._addressed & (1 << 19) else value_75._fields[19])
                            _stmt_stack[-1].append(value_76)
                            if value_76 is None:
                                raise PortableFault(1, None)
                            value_77 = value_76.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                            _stmt_stack[-1].append(value_78)
                            value_79 = _storage._copy_722c8d56560652(value_78, False)
                            _stmt_stack[-1].append(value_79)
                            value_73 = value_79
                        else:
                            value_80 = local_t2p_l24764_5d0a202d34_20
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = (value_81._fields[18].get() if value_81._addressed & (1 << 18) else value_81._fields[18])
                            _stmt_stack[-1].append(value_82)
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                            _stmt_stack[-1].append(value_84)
                            value_85 = _storage._copy_722c8d56560652(value_84, False)
                            _stmt_stack[-1].append(value_85)
                            value_73 = value_85
                        _roots.operands[0].append(value_73)
                        return value_73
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
                value_86 = local_t2p_l24763_742da0ce6e_0.get()
                value_87 = value_86 == "powerMonitor"
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l24764_5d0a202d34_20
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = (value_89._fields[7].get() if value_89._addressed & (1 << 7) else value_89._fields[7])
                        _stmt_stack[-1].append(value_90)
                        if value_90 is None:
                            raise PortableFault(1, None)
                        value_91 = value_90.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                        value_93 = value_92 != "darwin"
                        if value_93:
                            _stmt_stack.append([])
                            try:
                                value_94 = _Cell("t2p: Electron powerMonitor needs its selected Darwin profile")
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_94)
                                _stmt_stack[-1].append(value_95)
                                _roots.operands[0].append(value_95)
                                return value_95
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
                        value_96 = local_t2p_l24764_5d0a202d34_20
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        value_98 = (value_97._fields[17].get() if value_97._addressed & (1 << 17) else value_97._fields[17])
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98.get()
                        value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
                        value_101 = _storage._copy_722c8d56560652(value_100, False)
                        _roots.operands[0].append(value_101)
                        return value_101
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
                value_102 = local_t2p_l24763_742da0ce6e_0.get()
                value_103 = value_102 == "session"
                value_104 = value_103
                if not value_103:
                    value_105 = local_t2p_l24763_742da0ce6e_0.get()
                    value_106 = value_105 == "systemPreferences"
                    value_104 = value_106
                if value_104:
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l24764_5d0a202d34_20
                        if value_107 is None:
                            raise PortableFault(1, None)
                        value_108 = value_107.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = (value_108._fields[7].get() if value_108._addressed & (1 << 7) else value_108._fields[7])
                        _stmt_stack[-1].append(value_109)
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_110 = value_109.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
                        value_112 = value_111 != "darwin"
                        if value_112:
                            _stmt_stack.append([])
                            try:
                                value_113 = _Cell("t2p: Electron session bindings require their selected Darwin profile")
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_113)
                                _stmt_stack[-1].append(value_114)
                                _roots.operands[0].append(value_114)
                                return value_114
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
                        value_115 = local_t2p_l24763_742da0ce6e_0.get()
                        value_116 = value_115 == "session"
                        if value_116:
                            value_118 = local_t2p_l24764_5d0a202d34_20
                            if value_118 is None:
                                raise PortableFault(1, None)
                            value_119 = value_118.get()
                            _stmt_stack[-1].append(value_119)
                            value_120 = (value_119._fields[12].get() if value_119._addressed & (1 << 12) else value_119._fields[12])
                            _stmt_stack[-1].append(value_120)
                            if value_120 is None:
                                raise PortableFault(1, None)
                            value_121 = value_120.get()
                            _stmt_stack[-1].append(value_121)
                            value_122 = (value_121._fields[0].get() if value_121._addressed & (1 << 0) else value_121._fields[0])
                            _stmt_stack[-1].append(value_122)
                            value_123 = _storage._copy_722c8d56560652(value_122, False)
                            _stmt_stack[-1].append(value_123)
                            value_117 = value_123
                        else:
                            value_124 = local_t2p_l24764_5d0a202d34_20
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124.get()
                            _stmt_stack[-1].append(value_125)
                            value_126 = (value_125._fields[13].get() if value_125._addressed & (1 << 13) else value_125._fields[13])
                            _stmt_stack[-1].append(value_126)
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126.get()
                            _stmt_stack[-1].append(value_127)
                            value_128 = (value_127._fields[0].get() if value_127._addressed & (1 << 0) else value_127._fields[0])
                            _stmt_stack[-1].append(value_128)
                            value_129 = _storage._copy_722c8d56560652(value_128, False)
                            _stmt_stack[-1].append(value_129)
                            value_117 = value_129
                        _roots.operands[0].append(value_117)
                        return value_117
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
                value_130 = local_t2p_l24763_742da0ce6e_0.get()
                value_131 = value_130 == "randomUUID"
                if value_131:
                    try:
                        value_132 = local_t2p_l24764_5d0a202d34_20
                        if value_132 is None:
                            raise PortableFault(1, None)
                        value_133 = value_132.get()
                        value_134 = (value_133._fields[15].get() if value_133._addressed & (1 << 15) else value_133._fields[15])
                        value_135 = _storage._copy_722c8d56560652(value_134, False)
                        _roots.operands[0].append(value_135)
                        return value_135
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
                value_136 = local_t2p_l24763_742da0ce6e_0.get()
                value_137 = value_136 == "shell"
                if value_137:
                    _stmt_stack.append([])
                    try:
                        value_138 = local_t2p_l24764_5d0a202d34_20
                        if value_138 is None:
                            raise PortableFault(1, None)
                        value_139 = value_138.get()
                        _stmt_stack[-1].append(value_139)
                        value_140 = (value_139._fields[7].get() if value_139._addressed & (1 << 7) else value_139._fields[7])
                        _stmt_stack[-1].append(value_140)
                        if value_140 is None:
                            raise PortableFault(1, None)
                        value_141 = value_140.get()
                        _stmt_stack[-1].append(value_141)
                        value_142 = (value_141._fields[1].get() if value_141._addressed & (1 << 1) else value_141._fields[1])
                        value_143 = value_142 != "darwin"
                        if value_143:
                            _stmt_stack.append([])
                            try:
                                value_144 = _Cell("t2p: Electron shell requires its selected Darwin profile")
                                _stmt_stack[-1].append(value_144)
                                value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_144)
                                _stmt_stack[-1].append(value_145)
                                _roots.operands[0].append(value_145)
                                return value_145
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
                        value_146 = local_t2p_l24764_5d0a202d34_20
                        if value_146 is None:
                            raise PortableFault(1, None)
                        value_147 = value_146.get()
                        value_148 = (value_147._fields[14].get() if value_147._addressed & (1 << 14) else value_147._fields[14])
                        if value_148 is None:
                            raise PortableFault(1, None)
                        value_149 = value_148.get()
                        value_150 = (value_149._fields[0].get() if value_149._addressed & (1 << 0) else value_149._fields[0])
                        value_151 = _storage._copy_722c8d56560652(value_150, False)
                        _roots.operands[0].append(value_151)
                        return value_151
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
                value_152 = local_t2p_l24763_742da0ce6e_0.get()
                value_153 = value_152 == "protocol"
                if value_153:
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l24764_5d0a202d34_20
                        if value_154 is None:
                            raise PortableFault(1, None)
                        value_155 = value_154.get()
                        _stmt_stack[-1].append(value_155)
                        value_156 = (value_155._fields[7].get() if value_155._addressed & (1 << 7) else value_155._fields[7])
                        _stmt_stack[-1].append(value_156)
                        if value_156 is None:
                            raise PortableFault(1, None)
                        value_157 = value_156.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = (value_157._fields[1].get() if value_157._addressed & (1 << 1) else value_157._fields[1])
                        value_159 = value_158 != "darwin"
                        if value_159:
                            _stmt_stack.append([])
                            try:
                                value_160 = _Cell("t2p: Electron protocol requires its selected platform profile")
                                _stmt_stack[-1].append(value_160)
                                value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_160)
                                _stmt_stack[-1].append(value_161)
                                _roots.operands[0].append(value_161)
                                return value_161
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
                        value_162 = local_t2p_l24764_5d0a202d34_20
                        if value_162 is None:
                            raise PortableFault(1, None)
                        value_163 = value_162.get()
                        value_164 = (value_163._fields[11].get() if value_163._addressed & (1 << 11) else value_163._fields[11])
                        if value_164 is None:
                            raise PortableFault(1, None)
                        value_165 = value_164.get()
                        value_166 = (value_165._fields[0].get() if value_165._addressed & (1 << 0) else value_165._fields[0])
                        value_167 = _storage._copy_722c8d56560652(value_166, False)
                        _roots.operands[0].append(value_167)
                        return value_167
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
                value_168 = local_t2p_l24763_742da0ce6e_0.get()
                value_169 = value_168 == "dialog"
                if value_169:
                    try:
                        value_170 = local_t2p_l24764_5d0a202d34_20
                        if value_170 is None:
                            raise PortableFault(1, None)
                        value_171 = value_170.get()
                        value_172 = (value_171._fields[10].get() if value_171._addressed & (1 << 10) else value_171._fields[10])
                        if value_172 is None:
                            raise PortableFault(1, None)
                        value_173 = value_172.get()
                        value_174 = (value_173._fields[0].get() if value_173._addressed & (1 << 0) else value_173._fields[0])
                        value_175 = _storage._copy_722c8d56560652(value_174, False)
                        _roots.operands[0].append(value_175)
                        return value_175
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
                value_176 = local_t2p_l24763_742da0ce6e_0.get()
                value_177 = value_176 == "Menu"
                value_178 = value_177
                if not value_177:
                    value_179 = local_t2p_l24763_742da0ce6e_0.get()
                    value_180 = value_179 == "MenuItem"
                    value_178 = value_180
                if value_178:
                    _stmt_stack.append([])
                    try:
                        value_181 = local_t2p_l24764_5d0a202d34_20
                        if value_181 is None:
                            raise PortableFault(1, None)
                        value_182 = value_181.get()
                        _stmt_stack[-1].append(value_182)
                        value_183 = (value_182._fields[7].get() if value_182._addressed & (1 << 7) else value_182._fields[7])
                        _stmt_stack[-1].append(value_183)
                        if value_183 is None:
                            raise PortableFault(1, None)
                        value_184 = value_183.get()
                        _stmt_stack[-1].append(value_184)
                        value_185 = (value_184._fields[1].get() if value_184._addressed & (1 << 1) else value_184._fields[1])
                        value_186 = value_185 != "darwin"
                        if value_186:
                            _stmt_stack.append([])
                            try:
                                value_187 = _Cell("t2p: Electron Menu needs its selected Darwin profile")
                                _stmt_stack[-1].append(value_187)
                                value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_187)
                                _stmt_stack[-1].append(value_188)
                                _roots.operands[0].append(value_188)
                                return value_188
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
                        value_189 = local_t2p_l24763_742da0ce6e_0.get()
                        value_190 = value_189 == "Menu"
                        if value_190:
                            value_192 = local_t2p_l24764_5d0a202d34_20
                            if value_192 is None:
                                raise PortableFault(1, None)
                            value_193 = value_192.get()
                            _stmt_stack[-1].append(value_193)
                            value_194 = (value_193._fields[16].get() if value_193._addressed & (1 << 16) else value_193._fields[16])
                            _stmt_stack[-1].append(value_194)
                            if value_194 is None:
                                raise PortableFault(1, None)
                            value_195 = value_194.get()
                            _stmt_stack[-1].append(value_195)
                            value_196 = (value_195._fields[1].get() if value_195._addressed & (1 << 1) else value_195._fields[1])
                            _stmt_stack[-1].append(value_196)
                            value_197 = _storage._copy_722c8d56560652(value_196, False)
                            _stmt_stack[-1].append(value_197)
                            value_191 = value_197
                        else:
                            value_198 = local_t2p_l24764_5d0a202d34_20
                            if value_198 is None:
                                raise PortableFault(1, None)
                            value_199 = value_198.get()
                            _stmt_stack[-1].append(value_199)
                            value_200 = (value_199._fields[16].get() if value_199._addressed & (1 << 16) else value_199._fields[16])
                            _stmt_stack[-1].append(value_200)
                            if value_200 is None:
                                raise PortableFault(1, None)
                            value_201 = value_200.get()
                            _stmt_stack[-1].append(value_201)
                            value_202 = (value_201._fields[2].get() if value_201._addressed & (1 << 2) else value_201._fields[2])
                            _stmt_stack[-1].append(value_202)
                            value_203 = _storage._copy_722c8d56560652(value_202, False)
                            _stmt_stack[-1].append(value_203)
                            value_191 = value_203
                        _roots.operands[0].append(value_191)
                        return value_191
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
                value_204 = local_t2p_l24763_742da0ce6e_0.get()
                value_205 = value_204 == "clipboard"
                if value_205:
                    _stmt_stack.append([])
                    try:
                        value_206 = local_t2p_l24764_5d0a202d34_20
                        if value_206 is None:
                            raise PortableFault(1, None)
                        value_207 = value_206.get()
                        _stmt_stack[-1].append(value_207)
                        value_208 = (value_207._fields[7].get() if value_207._addressed & (1 << 7) else value_207._fields[7])
                        _stmt_stack[-1].append(value_208)
                        if value_208 is None:
                            raise PortableFault(1, None)
                        value_209 = value_208.get()
                        _stmt_stack[-1].append(value_209)
                        value_210 = (value_209._fields[1].get() if value_209._addressed & (1 << 1) else value_209._fields[1])
                        value_211 = value_210 != "darwin"
                        if value_211:
                            _stmt_stack.append([])
                            try:
                                value_212 = _Cell("t2p: Electron clipboard needs its selected platform profile")
                                _stmt_stack[-1].append(value_212)
                                value_213 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_212)
                                _stmt_stack[-1].append(value_213)
                                _roots.operands[0].append(value_213)
                                return value_213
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
                        value_214 = local_t2p_l24764_5d0a202d34_20
                        if value_214 is None:
                            raise PortableFault(1, None)
                        value_215 = value_214.get()
                        value_216 = (value_215._fields[9].get() if value_215._addressed & (1 << 9) else value_215._fields[9])
                        if value_216 is None:
                            raise PortableFault(1, None)
                        value_217 = value_216.get()
                        value_218 = (value_217._fields[0].get() if value_217._addressed & (1 << 0) else value_217._fields[0])
                        value_219 = _storage._copy_722c8d56560652(value_218, False)
                        _roots.operands[0].append(value_219)
                        return value_219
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
                value_220 = local_t2p_l24763_742da0ce6e_0.get()
                value_221 = value_220 == "process"
                if value_221:
                    try:
                        value_222 = local_t2p_l24764_5d0a202d34_20
                        if value_222 is None:
                            raise PortableFault(1, None)
                        value_223 = value_222.get()
                        value_224 = (value_223._fields[3].get() if value_223._addressed & (1 << 3) else value_223._fields[3])
                        value_225 = _storage._copy_722c8d56560652(value_224, False)
                        _roots.operands[0].append(value_225)
                        return value_225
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
                value_226 = local_t2p_l24763_742da0ce6e_0.get()
                value_227 = value_226 == "resolve"
                if value_227:
                    try:
                        value_228 = local_t2p_l24764_5d0a202d34_20
                        if value_228 is None:
                            raise PortableFault(1, None)
                        value_229 = value_228.get()
                        value_230 = (value_229._fields[4].get() if value_229._addressed & (1 << 4) else value_229._fields[4])
                        if value_230 is None:
                            raise PortableFault(1, None)
                        value_231 = value_230.get()
                        value_232 = (value_231._fields[1].get() if value_231._addressed & (1 << 1) else value_231._fields[1])
                        value_233 = _storage._copy_722c8d56560652(value_232, False)
                        _roots.operands[0].append(value_233)
                        return value_233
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
                value_234 = local_t2p_l24763_742da0ce6e_0.get()
                value_235 = value_234 == "extname"
                if value_235:
                    try:
                        value_236 = local_t2p_l24764_5d0a202d34_20
                        if value_236 is None:
                            raise PortableFault(1, None)
                        value_237 = value_236.get()
                        value_238 = (value_237._fields[4].get() if value_237._addressed & (1 << 4) else value_237._fields[4])
                        if value_238 is None:
                            raise PortableFault(1, None)
                        value_239 = value_238.get()
                        value_240 = (value_239._fields[2].get() if value_239._addressed & (1 << 2) else value_239._fields[2])
                        value_241 = _storage._copy_722c8d56560652(value_240, False)
                        _roots.operands[0].append(value_241)
                        return value_241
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
                value_242 = local_t2p_l24763_742da0ce6e_0.get()
                value_243 = value_242 == "sep"
                if value_243:
                    try:
                        value_244 = local_t2p_l24764_5d0a202d34_20
                        if value_244 is None:
                            raise PortableFault(1, None)
                        value_245 = value_244.get()
                        value_246 = (value_245._fields[4].get() if value_245._addressed & (1 << 4) else value_245._fields[4])
                        if value_246 is None:
                            raise PortableFault(1, None)
                        value_247 = value_246.get()
                        value_248 = (value_247._fields[3].get() if value_247._addressed & (1 << 3) else value_247._fields[3])
                        value_249 = _storage._copy_722c8d56560652(value_248, False)
                        _roots.operands[0].append(value_249)
                        return value_249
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
                value_250 = local_t2p_l24763_742da0ce6e_0.get()
                value_251 = value_250 == "fileURLToPath"
                if value_251:
                    try:
                        value_252 = local_t2p_l24764_5d0a202d34_20
                        if value_252 is None:
                            raise PortableFault(1, None)
                        value_253 = value_252.get()
                        value_254 = (value_253._fields[4].get() if value_253._addressed & (1 << 4) else value_253._fields[4])
                        if value_254 is None:
                            raise PortableFault(1, None)
                        value_255 = value_254.get()
                        value_256 = (value_255._fields[4].get() if value_255._addressed & (1 << 4) else value_255._fields[4])
                        value_257 = _storage._copy_722c8d56560652(value_256, False)
                        _roots.operands[0].append(value_257)
                        return value_257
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
                value_258 = local_t2p_l24763_742da0ce6e_0.get()
                value_259 = "t2p: main native binding is not admitted: " + value_258
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_260)
                _stmt_stack[-1].append(value_261)
                _roots.operands[0].append(value_261)
                return value_261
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

_linked_fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09 = False
def fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09(state, local_t2p_l24765_5099d1cfbe_0, local_t2p_l24766_8e9c6d1488_1) -> str:
    "Generated function: fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09"
    global _linked_fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09 = True
    with state._heap.frame(state, (local_t2p_l24765_5099d1cfbe_0, local_t2p_l24766_8e9c6d1488_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24765_5099d1cfbe_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                if value_5:
                    try:
                        value_6 = local_t2p_l24765_5099d1cfbe_0.get()
                        if value_6.tag != 4:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        return value_7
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
                value_8 = local_t2p_l24766_8e9c6d1488_1.get()
                value_9 = "t2p: native main " + value_8
                value_10 = value_9 + " requires its original string protocol"
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_11)
                _stmt_stack[-1].append(value_12)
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
                return ""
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

_linked_fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17 = False
def fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17(state, local_t2p_l24767_2480010461_0, local_t2p_l24768_56d7320684_1, local_t2p_l24769_2d0730c3f8_2):
    "Generated function: fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17"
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
    with state._heap.frame(state, (local_t2p_l24767_2480010461_0, local_t2p_l24768_56d7320684_1, local_t2p_l24769_2d0730c3f8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[23].get() if value_5._addressed & (1 << 23) else value_5._fields[23])
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: Electron main owner is retired")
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
                value_10 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[22].get() if value_11._addressed & (1 << 22) else value_11._fields[22])
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_d3a5a68f08cd9b(value_12, _roots.operands[-1])
                value_14 = value_13 == 1
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l24767_2480010461_0.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = (value_16._fields[22].get() if value_16._addressed & (1 << 22) else value_16._fields[22])
                        _stmt_stack[-1].append(value_17)
                        if value_17.tag != 1:
                            raise PortableFault(1, None)
                        value_18 = value_17._read(0)
                        _stmt_stack[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.invoke()
                        local_t2p_l24770_cc7bb1d8ca_23 = value_23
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
                        value_25 = local_t2p_l24767_2480010461_0.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[23].get() if value_26._addressed & (1 << 23) else value_26._fields[23])
                        value_28 = not (value_27)
                        if value_28:
                            _stmt_stack.append([])
                            try:
                                value_29 = _Cell("t2p: Electron main owner retired during its readiness check")
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_29)
                                _stmt_stack[-1].append(value_30)
                                _roots.operands[0].append(value_30)
                                return value_30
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
                        value_31 = local_t2p_l24770_cc7bb1d8ca_23
                        value_32 = not (value_31)
                        if value_32:
                            _stmt_stack.append([])
                            try:
                                value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell("Cannot create BrowserWindow before app is ready")
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_34, value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_37)
                                _stmt_stack[-1].append(value_38)
                                _roots.operands[0].append(value_38)
                                return value_38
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
                value_39 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _stmt_stack[-1].append(value_40)
                value_41 = (value_40._fields[7].get() if value_40._addressed & (1 << 7) else value_40._fields[7])
                _stmt_stack[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l24768_56d7320684_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _storage._copy_722c8d56560652(value_44, False)
                _stmt_stack[-1].append(value_45)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_46 = value_43.invoke(value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l24771_1b4ed6e937_46 = value_46
                _roots.scopes[-1].append(local_t2p_l24771_1b4ed6e937_46)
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
                value_48 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = (value_49._fields[23].get() if value_49._addressed & (1 << 23) else value_49._fields[23])
                value_51 = not (value_50)
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l24767_2480010461_0.get()
                        _stmt_stack[-1].append(value_52)
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = (value_53._fields[7].get() if value_53._addressed & (1 << 7) else value_53._fields[7])
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[6].get() if value_55._addressed & (1 << 6) else value_55._fields[6])
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l24771_1b4ed6e937_46
                        value_58 = _storage._copy_722c8d56560652(value_57, False)
                        _stmt_stack[-1].append(value_58)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_59 = value_56.invoke(value_58)
                        value_60 = not (value_59)
                        if value_60:
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l24767_2480010461_0.get()
                                _stmt_stack[-1].append(value_61)
                                if value_61 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_61.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = (value_62._fields[7].get() if value_62._addressed & (1 << 7) else value_62._fields[7])
                                _stmt_stack[-1].append(value_63)
                                if value_63 is None:
                                    raise PortableFault(1, None)
                                value_64 = value_63.get()
                                _stmt_stack[-1].append(value_64)
                                value_65 = (value_64._fields[5].get() if value_64._addressed & (1 << 5) else value_64._fields[5])
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l24771_1b4ed6e937_46
                                value_67 = _storage._copy_722c8d56560652(value_66, False)
                                _stmt_stack[-1].append(value_67)
                                if value_65 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_65.invoke(value_67)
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
                        value_69 = _Cell("t2p: Electron main retired during window creation")
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_69)
                        _stmt_stack[-1].append(value_70)
                        _roots.operands[0].append(value_70)
                        return value_70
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
                value_71 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_71)
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                _stmt_stack[-1].append(value_72)
                value_73 = (value_72._fields[22].get() if value_72._addressed & (1 << 22) else value_72._fields[22])
                _stmt_stack[-1].append(value_73)
                value_74 = _storage._copy_d3a5a68f08cd9b(value_73, False)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l24769_2d0730c3f8_2.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _storage._copy_722c8d56560652(value_76, False)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_24bb544553(state, value_75, value_78)
                _stmt_stack[-1].append(value_79)
                local_t2p_l24772_b06ecf928c_79 = value_79
                _roots.scopes[-1].append(local_t2p_l24772_b06ecf928c_79)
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
                value_81 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("WebContents")
                _stmt_stack[-1].append(value_85)
                with _roots.heap.scope_context:
                    try:
                        value_86 = [_Cell(item) for item in ("mainFrame", "setWindowOpenHandler", "on", "send",)]
                        value_87 = _Vector(value_86, 4)
                        local_t2p_l24773_ea6a74003a_87 = _roots.bind(_Cell(value_87))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = _roots.keep(local_t2p_l24773_ea6a74003a_87)
                    value_90 = value_89
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(False)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_84, value_85, value_91, value_92)
                _stmt_stack[-1].append(value_93)
                local_t2p_l24774_422b7a5cfa_93 = value_93
                _roots.scopes[-1].append(local_t2p_l24774_422b7a5cfa_93)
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
                value_95 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("WebFrameMain")
                _stmt_stack[-1].append(value_99)
                with _roots.heap.scope_context:
                    try:
                        value_100 = _Vector([], 0)
                        local_t2p_l24775_e8c8696a2e_100 = _roots.bind(_Cell(value_100))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l24775_e8c8696a2e_100)
                    value_103 = value_102
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(False)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_98, value_99, value_104, value_105)
                _stmt_stack[-1].append(value_106)
                local_t2p_l24776_9558ab1082_106 = value_106
                _roots.scopes[-1].append(local_t2p_l24776_9558ab1082_106)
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
                        value_108 = local_t2p_l24772_b06ecf928c_79
                        value_109 = _storage._copy_722c8d56560652(value_108, False)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l24771_1b4ed6e937_46
                        value_111 = _storage._copy_722c8d56560652(value_110, False)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l24774_422b7a5cfa_93
                        value_113 = _storage._copy_722c8d56560652(value_112, False)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l24776_9558ab1082_106
                        value_115 = _storage._copy_722c8d56560652(value_114, False)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = _Vector([], 0)
                                local_t2p_l24777_cbc9f95263_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l24777_cbc9f95263_116)
                            value_119 = value_118
                        with _roots.heap.scope_context:
                            try:
                                value_120 = _Vector([], 0)
                                local_t2p_l24778_4a389877c9_120 = _roots.bind(_Cell(value_120))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_122 = _roots.keep(local_t2p_l24778_4a389877c9_120)
                            value_123 = value_122
                        value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_124)
                        with _roots.heap.scope_context:
                            try:
                                value_125 = _Vector([], 0)
                                local_t2p_l24779_2179ab98b8_125 = _roots.bind(_Cell(value_125))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_127 = _roots.keep(local_t2p_l24779_2179ab98b8_125)
                            value_128 = value_127
                        value_129 = _roots.keep(Type_t2p_rt_electron_main_ts_JsMainWindow_302_7ca6150840(value_109, value_111, value_113, value_115, False, value_119, value_123, value_124, value_128))
                        local_t2p_l24780_54819dac84_129 = _roots.bind(_Cell(value_129))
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
                    value_131 = _roots.keep(local_t2p_l24780_54819dac84_129)
                    value_132 = value_131
                local_t2p_l24781_f9f50d1913_132 = value_132
                _roots.scopes[-1].append(local_t2p_l24781_f9f50d1913_132)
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
                value_134 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_134)
                if value_134 is None:
                    raise PortableFault(1, None)
                value_135 = value_134.get()
                _stmt_stack[-1].append(value_135)
                value_136 = (value_135._fields[8].get() if value_135._addressed & (1 << 8) else value_135._fields[8])
                _stmt_stack[-1].append(value_136)
                if value_136 is None:
                    raise PortableFault(1, None)
                value_137 = value_136.get()
                _stmt_stack[-1].append(value_137)
                value_138 = local_t2p_l24781_f9f50d1913_132
                value_139 = value_137.capacity
                try:
                    value_137.cells.append(_Cell(value_138))
                    value_140 = len(value_137.cells)
                    value_137.capacity = value_139 if value_140 <= value_139 else max(value_140, max(1, value_139 * 2))
                    if value_137.capacity != value_139:
                        value_137.owner = object()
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
                value_141 = local_t2p_l24772_b06ecf928c_79
                value_142 = _storage._copy_722c8d56560652(value_141, False)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("webContents")
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l24774_422b7a5cfa_93
                value_146 = _storage._copy_722c8d56560652(value_145, False)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_143, value_144, value_147)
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
                value_149 = local_t2p_l24774_422b7a5cfa_93
                value_150 = _storage._copy_722c8d56560652(value_149, False)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("mainFrame")
                _stmt_stack[-1].append(value_152)
                value_153 = local_t2p_l24776_9558ab1082_106
                value_154 = _storage._copy_722c8d56560652(value_153, False)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_151, value_152, value_155)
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
                value_157 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_157)
                if value_157 is None:
                    raise PortableFault(1, None)
                value_158 = value_157.get()
                _stmt_stack[-1].append(value_158)
                value_159 = (value_158._fields[22].get() if value_158._addressed & (1 << 22) else value_158._fields[22])
                _stmt_stack[-1].append(value_159)
                value_160 = _storage._copy_d3a5a68f08cd9b(value_159, False)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l24772_b06ecf928c_79
                value_163 = _storage._copy_722c8d56560652(value_162, False)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = local_t2p_l24771_1b4ed6e937_46
                value_166 = _storage._copy_722c8d56560652(value_165, False)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = local_t2p_l24771_1b4ed6e937_46
                value_171 = _storage._copy_722c8d56560652(value_170, False)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = local_t2p_l24781_f9f50d1913_132
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                def value_175(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8(state, capture0, capture1, capture2)
                    def clone():
                        value_176 = capture0.get()
                        value_177 = _Cell(value_176)
                        value_178 = capture1.get()
                        value_179 = _storage._copy_722c8d56560652(value_178, True)
                        value_180 = _Cell(value_179)
                        value_181 = capture2.get()
                        value_182 = _Cell(value_181)
                        return value_175(value_177, value_180, value_182)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8), (state, capture0, capture1, capture2,))
                value_183 = _roots.keep(value_175(value_169, value_172, value_174))
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_17bb124003(state, value_161, value_164, value_167, value_184)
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
                value_186 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_186)
                if value_186 is None:
                    raise PortableFault(1, None)
                value_187 = value_186.get()
                _stmt_stack[-1].append(value_187)
                value_188 = (value_187._fields[22].get() if value_187._addressed & (1 << 22) else value_187._fields[22])
                _stmt_stack[-1].append(value_188)
                value_189 = _storage._read_tag_d3a5a68f08cd9b(value_188, _roots.operands[-1])
                value_190 = value_189 == 0
                if value_190:
                    _stmt_stack.append([])
                    try:
                        value_191 = local_t2p_l24772_b06ecf928c_79
                        value_192 = _storage._copy_722c8d56560652(value_191, False)
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell("once")
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell("once")
                        _stmt_stack[-1].append(value_195)
                        value_196 = local_t2p_l24772_b06ecf928c_79
                        value_197 = _storage._copy_722c8d56560652(value_196, False)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = local_t2p_l24781_f9f50d1913_132
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        def value_201(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_202 = capture0.get()
                                value_203 = _storage._copy_722c8d56560652(value_202, True)
                                value_204 = _Cell(value_203)
                                value_205 = capture1.get()
                                value_206 = _Cell(value_205)
                                return value_201(value_204, value_206)
                            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27), (state, capture0, capture1,))
                        value_207 = _roots.keep(value_201(value_198, value_200))
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_195, value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_193, value_194, value_210)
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
                value_212 = local_t2p_l24772_b06ecf928c_79
                value_213 = _storage._copy_722c8d56560652(value_212, False)
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell("loadFile")
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell("loadFile")
                _stmt_stack[-1].append(value_216)
                value_217 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = local_t2p_l24771_1b4ed6e937_46
                value_220 = _storage._copy_722c8d56560652(value_219, False)
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = local_t2p_l24772_b06ecf928c_79
                value_223 = _storage._copy_722c8d56560652(value_222, False)
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                def value_225(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_226 = capture0.get()
                        value_227 = _Cell(value_226)
                        value_228 = capture1.get()
                        value_229 = _storage._copy_722c8d56560652(value_228, True)
                        value_230 = _Cell(value_229)
                        value_231 = capture2.get()
                        value_232 = _storage._copy_722c8d56560652(value_231, True)
                        value_233 = _Cell(value_232)
                        return value_225(value_227, value_230, value_233)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17), (state, capture0, capture1, capture2,))
                value_234 = _roots.keep(value_225(value_218, value_221, value_224))
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_216, value_235)
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_214, value_215, value_237)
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
                value_239 = local_t2p_l24772_b06ecf928c_79
                value_240 = _storage._copy_722c8d56560652(value_239, False)
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell("show")
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell("show")
                _stmt_stack[-1].append(value_243)
                value_244 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = local_t2p_l24771_1b4ed6e937_46
                value_247 = _storage._copy_722c8d56560652(value_246, False)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                def value_249(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_250 = capture0.get()
                        value_251 = _Cell(value_250)
                        value_252 = capture1.get()
                        value_253 = _storage._copy_722c8d56560652(value_252, True)
                        value_254 = _Cell(value_253)
                        return value_249(value_251, value_254)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5), (state, capture0, capture1,))
                value_255 = _roots.keep(value_249(value_245, value_248))
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_243, value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_241, value_242, value_258)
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
                value_260 = local_t2p_l24772_b06ecf928c_79
                value_261 = _storage._copy_722c8d56560652(value_260, False)
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell("destroy")
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell("destroy")
                _stmt_stack[-1].append(value_264)
                value_265 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = local_t2p_l24771_1b4ed6e937_46
                value_268 = _storage._copy_722c8d56560652(value_267, False)
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                def value_270(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_271 = capture0.get()
                        value_272 = _Cell(value_271)
                        value_273 = capture1.get()
                        value_274 = _storage._copy_722c8d56560652(value_273, True)
                        value_275 = _Cell(value_274)
                        return value_270(value_272, value_275)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5), (state, capture0, capture1,))
                value_276 = _roots.keep(value_270(value_266, value_269))
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_264, value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_262, value_263, value_279)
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
                value_281 = local_t2p_l24767_2480010461_0.get()
                _stmt_stack[-1].append(value_281)
                if value_281 is None:
                    raise PortableFault(1, None)
                value_282 = value_281.get()
                _stmt_stack[-1].append(value_282)
                value_283 = (value_282._fields[22].get() if value_282._addressed & (1 << 22) else value_282._fields[22])
                _stmt_stack[-1].append(value_283)
                value_284 = _storage._read_tag_d3a5a68f08cd9b(value_283, _roots.operands[-1])
                value_285 = value_284 == 0
                if value_285:
                    _stmt_stack.append([])
                    try:
                        value_286 = local_t2p_l24772_b06ecf928c_79
                        value_287 = _storage._copy_722c8d56560652(value_286, False)
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell("isDestroyed")
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell("isDestroyed")
                        _stmt_stack[-1].append(value_290)
                        value_291 = local_t2p_l24767_2480010461_0.get()
                        _stmt_stack[-1].append(value_291)
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = local_t2p_l24771_1b4ed6e937_46
                        value_294 = _storage._copy_722c8d56560652(value_293, False)
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = local_t2p_l24781_f9f50d1913_132
                        value_297 = _Cell(value_296)
                        _stmt_stack[-1].append(value_297)
                        def value_298(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_299 = capture0.get()
                                value_300 = _Cell(value_299)
                                value_301 = capture1.get()
                                value_302 = _storage._copy_722c8d56560652(value_301, True)
                                value_303 = _Cell(value_302)
                                value_304 = capture2.get()
                                value_305 = _Cell(value_304)
                                return value_298(value_300, value_303, value_305)
                            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777), (state, capture0, capture1, capture2,))
                        value_306 = _roots.keep(value_298(value_292, value_295, value_297))
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_290, value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = _Cell(value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_288, value_289, value_309)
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
                value_311 = local_t2p_l24774_422b7a5cfa_93
                value_312 = _storage._copy_722c8d56560652(value_311, False)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell("setWindowOpenHandler")
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell("setWindowOpenHandler")
                _stmt_stack[-1].append(value_315)
                value_316 = local_t2p_l24781_f9f50d1913_132
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                def value_318(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_319 = capture0.get()
                        value_320 = _Cell(value_319)
                        return value_318(value_320)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e), (state, capture0,))
                value_321 = _roots.keep(value_318(value_317))
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_315, value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                value_325 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_313, value_314, value_324)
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
                value_326 = local_t2p_l24774_422b7a5cfa_93
                value_327 = _storage._copy_722c8d56560652(value_326, False)
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell(value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = _Cell("on")
                _stmt_stack[-1].append(value_329)
                value_330 = _Cell("on")
                _stmt_stack[-1].append(value_330)
                value_331 = local_t2p_l24774_422b7a5cfa_93
                value_332 = _storage._copy_722c8d56560652(value_331, False)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell(value_332)
                _stmt_stack[-1].append(value_333)
                value_334 = local_t2p_l24781_f9f50d1913_132
                value_335 = _Cell(value_334)
                _stmt_stack[-1].append(value_335)
                def value_336(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_337 = capture0.get()
                        value_338 = _storage._copy_722c8d56560652(value_337, True)
                        value_339 = _Cell(value_338)
                        value_340 = capture1.get()
                        value_341 = _Cell(value_340)
                        return value_336(value_339, value_341)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa), (state, capture0, capture1,))
                value_342 = _roots.keep(value_336(value_333, value_335))
                value_343 = _Cell(value_342)
                _stmt_stack[-1].append(value_343)
                value_344 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_330, value_343)
                _stmt_stack[-1].append(value_344)
                value_345 = _Cell(value_344)
                _stmt_stack[-1].append(value_345)
                value_346 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_328, value_329, value_345)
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
                value_347 = local_t2p_l24772_b06ecf928c_79
                value_348 = _storage._copy_722c8d56560652(value_347, False)
                _roots.operands[0].append(value_348)
                return value_348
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

_linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444 = False
def fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444(state, local_t2p_l24782_2643f0d14c_0):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444, unit_583df7cec974, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444 = True
    with state._heap.frame(state, (local_t2p_l24782_2643f0d14c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24782_2643f0d14c_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_583df7cec974.Type_t2p_rt_electron_window_transitions_ts_Js_246302e526._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8(state, value_3, value_5, value_7, value_9)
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

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c = False
def fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c(state, local_t2p_l24783_6ed85d99e1_0, local_t2p_l24784_327e215e8e_1, local_t2p_l24785_86e4314aff_2):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c, unit_583df7cec974, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c = True
    with state._heap.frame(state, (local_t2p_l24783_6ed85d99e1_0, local_t2p_l24784_327e215e8e_1, local_t2p_l24785_86e4314aff_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24784_327e215e8e_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_6)
                value_8 = not (value_7)
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l24785_86e4314aff_2.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._copy_722c8d56560652(value_10, False)
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_12)
                    value_14 = not (value_13)
                    value_9 = value_14
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: Electron main timers require a callable scheduler and cancellation pair")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_15)
                        _stmt_stack[-1].append(value_16)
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
                value_17 = local_t2p_l24783_6ed85d99e1_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l24784_327e215e8e_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l24785_86e4314aff_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_583df7cec974.Type_t2p_rt_electron_window_transitions_ts_Js_246302e526._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8(state, value_18, value_21, value_24, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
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

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b = False
def fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b(state, local_t2p_l24786_90ef127b82_0, local_t2p_l24787_cc0f5c4848_1, local_t2p_l24788_b202692549_2, local_t2p_l24789_26d4ffd5e9_3):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b, unit_583df7cec974, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b = True
    with state._heap.frame(state, (local_t2p_l24786_90ef127b82_0, local_t2p_l24787_cc0f5c4848_1, local_t2p_l24788_b202692549_2, local_t2p_l24789_26d4ffd5e9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24786_90ef127b82_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = value_7 != "darwin"
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: window transition methods require the selected Darwin profile")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_9)
                        _stmt_stack[-1].append(value_10)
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
                value_11 = local_t2p_l24787_cc0f5c4848_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_13)
                value_15 = not (value_14)
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l24788_b202692549_2.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _storage._copy_722c8d56560652(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_19)
                    value_21 = not (value_20)
                    value_16 = value_21
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_22 = _Cell("t2p: Electron window timers require callable schedule and cancel")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_22)
                        _stmt_stack[-1].append(value_23)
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
                value_24 = local_t2p_l24786_90ef127b82_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l24787_cc0f5c4848_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l24788_b202692549_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l24789_26d4ffd5e9_3.get()
                _stmt_stack[-1].append(value_32)
                value_33 = value_32
                _stmt_stack[-1].append(value_33)
                value_34 = unit_583df7cec974.Type_t2p_rt_electron_window_transitions_ts_Js_246302e526(1, (value_33,))
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8(state, value_25, value_28, value_31, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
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

_linked_fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2 = False
def fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2(state, local_t2p_l24790_5b24f58236_0):
    "Generated function: fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2"
    global _linked_fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2, unit_2c6c4e2fd794, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2:
        from pcc_electron.runtime.units.runtime_source import electron_main_process_14eaa25968 as unit_2c6c4e2fd794
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2 = True
    with state._heap.frame(state, (local_t2p_l24790_5b24f58236_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24790_5b24f58236_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = value_4 == "darwin"
                value_6 = value_5
                if value_5:
                    value_7 = unit_2c6c4e2fd794.fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a(state)
                    value_6 = value_7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_8 = unit_2c6c4e2fd794.fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90(state)
                        _stmt_stack[-1].append(value_8)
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
                value_9 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("Electron main process")
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Cell("platform")
                        value_15 = _Vector([value_14], 1)
                        local_t2p_l24791_64ceb48e68_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l24791_64ceb48e68_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_12, value_13, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l24792_29cf84c8d7_21 = value_21
                _roots.scopes[-1].append(local_t2p_l24792_29cf84c8d7_21)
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
                value_23 = local_t2p_l24792_29cf84c8d7_21
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("platform")
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l24790_5b24f58236_0.get()
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_25, value_26, value_32)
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
                value_34 = local_t2p_l24792_29cf84c8d7_21
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _roots.operands[0].append(value_35)
                return value_35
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

_linked_fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8 = False
def fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8(state, local_t2p_l24793_18a48ca3a5_0, local_t2p_l24794_8961fe7c18_1, local_t2p_l24795_39e1257367_2, local_t2p_l24796_3379af4613_3):
    "Generated function: fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8"
    global _linked_fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8, unit_0b3ca18efdac, unit_3d3b7cf4586c, unit_3eb77e304436, unit_4af26af0e95d, unit_583df7cec974, unit_59bd8e19b0fc, unit_6cd19567df97, unit_6ec0dbd18efc, unit_7687066f878b, unit_76da72ea933b, unit_7b3fe7ddb961, unit_7b538c3c2577, unit_8214ab73f18b, unit_8a4da01f0481, unit_978244ecfe9e, unit_99ce90b43d1a, unit_a2eb108baab0, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ade2c7ca0b21, unit_b6ca6f9f2f50, unit_c2ac3f5fb2c9, unit_c790a5ee1f15, unit_cda52676dcd1, unit_d31aac0c3202, unit_de618a50001c, unit_f0718a1c1525, unit_f27a6b9cd6f7, unit_f352d4d30781, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8:
        from pcc_electron.runtime.units.runtime_source import electron_theme_376882be75 as unit_0b3ca18efdac
        from pcc_electron.runtime.units.runtime_source import electron_session_f1f64b73b0 as unit_3d3b7cf4586c
        from pcc_electron.runtime.units.runtime_source import electron_media_preferences_411700423f as unit_3eb77e304436
        from pcc_electron.runtime.units.runtime_source import electron_shell_835778eeb0 as unit_4af26af0e95d
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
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
        from pcc_node_runtime.runtime.units.runtime_source.node_fetch_24d56abf56.functions import part_5 as unit_b6ca6f9f2f50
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
    with state._heap.frame(state, (local_t2p_l24793_18a48ca3a5_0, local_t2p_l24794_8961fe7c18_1, local_t2p_l24795_39e1257367_2, local_t2p_l24796_3379af4613_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24793_18a48ca3a5_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = value_7 != "darwin"
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l24793_18a48ca3a5_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                    value_13 = value_12 != "linux"
                    value_9 = value_13
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: this main path/URL host profile needs independent admission")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_14)
                        _stmt_stack[-1].append(value_15)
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
                        value_16 = [_Cell(item) for item in ("Object", "Reflect", "Date", "Array", "String", "Number", "Boolean", "JSON", "Promise", "Error", "AggregateError", "TypeError", "RangeError", "ReferenceError", "SyntaxError", "Symbol", "Map", "Set", "WeakMap", "WeakSet", "parseInt", "parseFloat", "isNaN", "isFinite", "undefined", "NaN", "Infinity", "URL", "process", "globalThis",)]
                        value_17 = _Vector(value_16, 30)
                        local_t2p_l24797_0d069e9c08_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l24797_0d069e9c08_17)
                    value_20 = value_19
                local_t2p_l24798_ae4c8cf8f5_20 = value_20
                _roots.scopes[-1].append(local_t2p_l24798_ae4c8cf8f5_20)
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
                        value_22 = [_Cell(item) for item in ("decodeURIComponent", "URIError", "Response", "Uint8Array",)]
                        value_23 = _Vector(value_22, 4)
                        local_t2p_l24799_55834726b0_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l24799_55834726b0_23)
                    value_26 = value_25
                local_t2p_l24800_16d80662e0_26 = value_26
                _roots.scopes[-1].append(local_t2p_l24800_16d80662e0_26)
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
                value_28 = local_t2p_l24798_ae4c8cf8f5_20
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = len(value_29.cells)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = float(value_31)
                local_t2p_l24801_80e1ca7034_32 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l24802_cf1c83b09c_33 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_35 = local_t2p_l24802_cf1c83b09c_33
                            value_36 = local_t2p_l24800_16d80662e0_26
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_38 = len(value_37.cells)
                            value_39 = int(value_38) & ((1 << 64) - 1)
                            value_40 = float(value_39)
                            value_41 = value_35 < value_40
                            value_42 = value_41
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_42:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_43 = local_t2p_l24798_ae4c8cf8f5_20
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l24800_16d80662e0_26
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l24802_cf1c83b09c_33
                                value_48 = value_47
                                if math.isnan(value_48):
                                    value_48 = 0
                                elif math.isinf(value_48):
                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                else:
                                    value_48 = int(value_48)
                                value_49 = int(value_48) & ((1 << 64) - 1)
                                if value_49 < 0 or value_49 >= len(value_46.cells):
                                    raise PortableFault(1, None)
                                value_50 = value_46.cells[value_49].get()
                                value_51 = value_44.capacity
                                try:
                                    value_44.cells.append(_Cell(value_50))
                                    value_52 = len(value_44.cells)
                                    value_44.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                                    if value_44.capacity != value_51:
                                        value_44.owner = object()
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
                                value_53 = local_t2p_l24802_cf1c83b09c_33
                                value_54 = value_53 + 1.0
                                local_t2p_l24802_cf1c83b09c_33 = value_54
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
                value_55 = local_t2p_l24794_8961fe7c18_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _storage._read_tag_722c8d56560652(value_55, _roots.operands[-1])
                value_57 = value_56 != 0
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l24798_ae4c8cf8f5_20
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = value_59.capacity
                        try:
                            value_59.cells.append(_Cell("setTimeout"))
                            value_61 = len(value_59.cells)
                            value_59.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                            if value_59.capacity != value_60:
                                value_59.owner = object()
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
                        value_62 = local_t2p_l24798_ae4c8cf8f5_20
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = value_63.capacity
                        try:
                            value_63.cells.append(_Cell("clearTimeout"))
                            value_65 = len(value_63.cells)
                            value_63.capacity = value_64 if value_65 <= value_64 else max(value_65, max(1, value_64 * 2))
                            if value_63.capacity != value_64:
                                value_63.owner = object()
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
                value_66 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("Electron main global")
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l24798_ae4c8cf8f5_20
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(False)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_69, value_70, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                local_t2p_l24803_3ba21a7f8d_74 = value_74
                _roots.scopes[-1].append(local_t2p_l24803_3ba21a7f8d_74)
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
                value_76 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("Electron app")
                _stmt_stack[-1].append(value_80)
                with _roots.heap.scope_context:
                    try:
                        value_81 = _Cell("getAppPath")
                        value_82 = _Vector([value_81], 1)
                        local_t2p_l24804_e45ae10797_82 = _roots.bind(_Cell(value_82))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l24804_e45ae10797_82)
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(False)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_79, value_80, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                local_t2p_l24805_607dd1306d_88 = value_88
                _roots.scopes[-1].append(local_t2p_l24805_607dd1306d_88)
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
                value_90 = local_t2p_l24793_18a48ca3a5_0.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2(state, value_91)
                _stmt_stack[-1].append(value_92)
                local_t2p_l24806_05b5ece089_92 = value_92
                _roots.scopes[-1].append(local_t2p_l24806_05b5ece089_92)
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
                        def value_94():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_main_ts_t2p_static_fn_12_f0b2815a60(state, _Cell(argument0))
                            def clone():
                                return value_94()
                            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_12_f0b2815a60, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_12_f0b2815a60), (state, ))
                        value_95 = _roots.keep(value_94())
                        value_96 = _roots.keep(unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_95))
                        local_t2p_l24807_5b415ca7a6_96 = _roots.bind(_Cell(value_96))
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
                    value_98 = _roots.keep(local_t2p_l24807_5b415ca7a6_96)
                    value_99 = value_98
                local_t2p_l24808_0968f041cf_99 = value_99
                _roots.scopes[-1].append(local_t2p_l24808_0968f041cf_99)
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
                value_101 = unit_ade2c7ca0b21.fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a(state)
                _stmt_stack[-1].append(value_101)
                local_t2p_l24809_144c35c2cf_101 = value_101
                _roots.scopes[-1].append(local_t2p_l24809_144c35c2cf_101)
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
                value_103 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf(state)
                _stmt_stack[-1].append(value_103)
                local_t2p_l24810_3d8ee0d5ef_103 = value_103
                _roots.scopes[-1].append(local_t2p_l24810_3d8ee0d5ef_103)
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
                value_105 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2(state)
                _stmt_stack[-1].append(value_105)
                local_t2p_l24811_fbe9e57542_105 = value_105
                _roots.scopes[-1].append(local_t2p_l24811_fbe9e57542_105)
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
                value_107 = local_t2p_l24803_3ba21a7f8d_74
                value_108 = _storage._copy_722c8d56560652(value_107, False)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87(state, value_109)
                _stmt_stack[-1].append(value_110)
                local_t2p_l24812_88da5e76c9_110 = value_110
                _roots.scopes[-1].append(local_t2p_l24812_88da5e76c9_110)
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
                value_112 = local_t2p_l24810_3d8ee0d5ef_103
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.get()
                _stmt_stack[-1].append(value_113)
                value_114 = (value_113._fields[1].get() if value_113._addressed & (1 << 1) else value_113._fields[1])
                _stmt_stack[-1].append(value_114)
                value_115 = _storage._copy_722c8d56560652(value_114, False)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675(state, value_116)
                _stmt_stack[-1].append(value_117)
                local_t2p_l24813_3c543cc4cc_117 = value_117
                _roots.scopes[-1].append(local_t2p_l24813_3c543cc4cc_117)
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
                value_119 = local_t2p_l24808_0968f041cf_99
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l24803_3ba21a7f8d_74
                value_122 = _storage._copy_722c8d56560652(value_121, False)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_d31aac0c3202.fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b(state, value_120, value_123)
                _stmt_stack[-1].append(value_124)
                local_t2p_l24814_e09468c871_124 = value_124
                _roots.scopes[-1].append(local_t2p_l24814_e09468c871_124)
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
                value_126 = local_t2p_l24808_0968f041cf_99
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l24814_e09468c871_124
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = local_t2p_l24810_3d8ee0d5ef_103
                if value_130 is None:
                    raise PortableFault(1, None)
                value_131 = value_130.get()
                _stmt_stack[-1].append(value_131)
                value_132 = (value_131._fields[1].get() if value_131._addressed & (1 << 1) else value_131._fields[1])
                _stmt_stack[-1].append(value_132)
                value_133 = _storage._copy_722c8d56560652(value_132, False)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_3d3b7cf4586c.fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731(state, value_127, value_129, value_134, value_138)
                _stmt_stack[-1].append(value_139)
                local_t2p_l24815_e50751e548_139 = value_139
                _roots.scopes[-1].append(local_t2p_l24815_e50751e548_139)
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
                value_141 = local_t2p_l24796_3379af4613_3.get()
                _stmt_stack[-1].append(value_141)
                value_142 = _storage._copy_ac1bd270f35fe2(value_141, False)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = local_t2p_l24808_0968f041cf_99
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = local_t2p_l24810_3d8ee0d5ef_103
                if value_146 is None:
                    raise PortableFault(1, None)
                value_147 = value_146.get()
                _stmt_stack[-1].append(value_147)
                value_148 = (value_147._fields[0].get() if value_147._addressed & (1 << 0) else value_147._fields[0])
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = local_t2p_l24811_fbe9e57542_105
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_a09be47576(state, value_143, value_145, value_149, value_151)
                _stmt_stack[-1].append(value_152)
                local_t2p_l24816_66c8bb2692_152 = value_152
                _roots.scopes[-1].append(local_t2p_l24816_66c8bb2692_152)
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
                        value_154 = local_t2p_l24803_3ba21a7f8d_74
                        value_155 = _storage._copy_722c8d56560652(value_154, False)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l24805_607dd1306d_88
                        value_157 = _storage._copy_722c8d56560652(value_156, False)
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l24816_66c8bb2692_152
                        value_159 = _storage._copy_d3a5a68f08cd9b(value_158, False)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_160)
                        value_161 = local_t2p_l24806_05b5ece089_92
                        value_162 = _storage._copy_722c8d56560652(value_161, False)
                        _stmt_stack[-1].append(value_162)
                        value_163 = local_t2p_l24809_144c35c2cf_101
                        value_164 = local_t2p_l24808_0968f041cf_99
                        value_165 = local_t2p_l24808_0968f041cf_99
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c(state, value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = local_t2p_l24793_18a48ca3a5_0.get()
                        _stmt_stack[-1].append(value_168)
                        with _roots.heap.scope_context:
                            try:
                                value_169 = _Vector([], 0)
                                local_t2p_l24817_5b5a163522_169 = _roots.bind(_Cell(value_169))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_171 = _roots.keep(local_t2p_l24817_5b5a163522_169)
                            value_172 = value_171
                        value_173 = unit_99ce90b43d1a.fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b(state)
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_7b538c3c2577.fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc(state)
                        _stmt_stack[-1].append(value_174)
                        value_175 = local_t2p_l24814_e09468c871_124
                        value_176 = local_t2p_l24815_e50751e548_139
                        value_177 = local_t2p_l24810_3d8ee0d5ef_103
                        if value_177 is None:
                            raise PortableFault(1, None)
                        value_178 = value_177.get()
                        _stmt_stack[-1].append(value_178)
                        value_179 = (value_178._fields[1].get() if value_178._addressed & (1 << 1) else value_178._fields[1])
                        _stmt_stack[-1].append(value_179)
                        value_180 = _storage._copy_722c8d56560652(value_179, False)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_3eb77e304436.fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2(state, value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_4af26af0e95d.fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff(state)
                        _stmt_stack[-1].append(value_183)
                        value_184 = unit_f0718a1c1525.fn_t2p_rt_electron_node_uuid_ts_jsElectronN_41b35d76d1(state)
                        _stmt_stack[-1].append(value_184)
                        value_185 = local_t2p_l24813_3c543cc4cc_117
                        value_186 = local_t2p_l24808_0968f041cf_99
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = local_t2p_l24810_3d8ee0d5ef_103
                        if value_188 is None:
                            raise PortableFault(1, None)
                        value_189 = value_188.get()
                        _stmt_stack[-1].append(value_189)
                        value_190 = (value_189._fields[0].get() if value_189._addressed & (1 << 0) else value_189._fields[0])
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_6cd19567df97.fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc(state, value_187, value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = local_t2p_l24812_88da5e76c9_110
                        value_194 = local_t2p_l24812_88da5e76c9_110
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = local_t2p_l24813_3c543cc4cc_117
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = local_t2p_l24810_3d8ee0d5ef_103
                        if value_198 is None:
                            raise PortableFault(1, None)
                        value_199 = value_198.get()
                        _stmt_stack[-1].append(value_199)
                        value_200 = (value_199._fields[1].get() if value_199._addressed & (1 << 1) else value_199._fields[1])
                        _stmt_stack[-1].append(value_200)
                        value_201 = _storage._copy_722c8d56560652(value_200, False)
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = local_t2p_l24808_0968f041cf_99
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = unit_a2eb108baab0.fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c(state, value_195, value_197, value_202, value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = local_t2p_l24811_fbe9e57542_105
                        value_207 = local_t2p_l24810_3d8ee0d5ef_103
                        if value_207 is None:
                            raise PortableFault(1, None)
                        value_208 = value_207.get()
                        _stmt_stack[-1].append(value_208)
                        value_209 = (value_208._fields[1].get() if value_208._addressed & (1 << 1) else value_208._fields[1])
                        _stmt_stack[-1].append(value_209)
                        value_210 = _storage._copy_722c8d56560652(value_209, False)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = local_t2p_l24811_fbe9e57542_105
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = local_t2p_l24808_0968f041cf_99
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = local_t2p_l24803_3ba21a7f8d_74
                        value_217 = _storage._copy_722c8d56560652(value_216, False)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_0b3ca18efdac.fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c(state, value_211, value_213, value_215, value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _roots.keep(Type_t2p_rt_electron_main_ts_JsElectronMain_3_376399bd52(value_155, value_157, value_160, value_162, value_163, value_164, value_167, value_168, value_172, value_173, value_174, value_175, value_176, value_182, value_183, value_184, value_185, value_192, value_193, value_205, value_219, value_206, value_159, True))
                        local_t2p_l24818_00948b172c_220 = _roots.bind(_Cell(value_220))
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
                    value_222 = _roots.keep(local_t2p_l24818_00948b172c_220)
                    value_223 = value_222
                local_t2p_l24819_87c5d388f1_223 = value_223
                _roots.scopes[-1].append(local_t2p_l24819_87c5d388f1_223)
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
                value_225 = None
                try:
                    value_227 = local_t2p_l24808_0968f041cf_99
                    if value_227 is None:
                        raise PortableFault(1, None)
                    value_228 = value_227.get()
                    _stmt_stack[-1].append(value_228)
                    value_226 = value_228
                except PortableFault as value_229:
                    value_225 = value_229
                    value_226 = None
                value_230 = local_t2p_l24819_87c5d388f1_223
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                def value_232(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620(state, capture0, _Cell(argument1))
                    def clone():
                        value_233 = capture0.get()
                        value_234 = _Cell(value_233)
                        return value_232(value_234)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620), (state, capture0,))
                value_235 = _roots.keep(value_232(value_231))
                if value_225 is not None:
                    raise value_225
                value_226._cell(0).value = value_235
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
                    local_t2p_l24820_f80104fd03_235 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_237 = local_t2p_l24820_f80104fd03_235
                            value_238 = local_t2p_l24801_80e1ca7034_32
                            value_239 = value_237 < value_238
                            value_240 = value_239
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_240:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_241 = local_t2p_l24803_3ba21a7f8d_74
                                value_242 = _storage._copy_722c8d56560652(value_241, False)
                                _stmt_stack[-1].append(value_242)
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = local_t2p_l24798_ae4c8cf8f5_20
                                if value_244 is None:
                                    raise PortableFault(1, None)
                                value_245 = value_244.get()
                                _stmt_stack[-1].append(value_245)
                                value_246 = local_t2p_l24820_f80104fd03_235
                                value_247 = value_246
                                if math.isnan(value_247):
                                    value_247 = 0
                                elif math.isinf(value_247):
                                    value_247 = ((1 << 64) - 1) if value_247 > 0 else 0
                                else:
                                    value_247 = int(value_247)
                                value_248 = int(value_247) & ((1 << 64) - 1)
                                if value_248 < 0 or value_248 >= len(value_245.cells):
                                    raise PortableFault(1, None)
                                value_249 = value_245.cells[value_248].get()
                                value_250 = _Cell(value_249)
                                _stmt_stack[-1].append(value_250)
                                value_251 = local_t2p_l24798_ae4c8cf8f5_20
                                if value_251 is None:
                                    raise PortableFault(1, None)
                                value_252 = value_251.get()
                                _stmt_stack[-1].append(value_252)
                                value_253 = local_t2p_l24820_f80104fd03_235
                                value_254 = value_253
                                if math.isnan(value_254):
                                    value_254 = 0
                                elif math.isinf(value_254):
                                    value_254 = ((1 << 64) - 1) if value_254 > 0 else 0
                                else:
                                    value_254 = int(value_254)
                                value_255 = int(value_254) & ((1 << 64) - 1)
                                if value_255 < 0 or value_255 >= len(value_252.cells):
                                    raise PortableFault(1, None)
                                value_256 = value_252.cells[value_255].get()
                                value_257 = _Cell(value_256)
                                _stmt_stack[-1].append(value_257)
                                value_258 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, value_257)
                                _stmt_stack[-1].append(value_258)
                                value_259 = _Cell(value_258)
                                _stmt_stack[-1].append(value_259)
                                value_260 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_243, value_250, value_259)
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
                                value_261 = local_t2p_l24820_f80104fd03_235
                                value_262 = value_261 + 1.0
                                local_t2p_l24820_f80104fd03_235 = value_262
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
                value_263 = local_t2p_l24803_3ba21a7f8d_74
                value_264 = _storage._read_tag_722c8d56560652(value_263, _roots.operands[-1])
                value_265 = value_264 == 7
                if value_265:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l24821_ab3834be95_265 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_267 = local_t2p_l24821_ab3834be95_265
                                    value_268 = local_t2p_l24800_16d80662e0_26
                                    if value_268 is None:
                                        raise PortableFault(1, None)
                                    value_269 = value_268.get()
                                    value_270 = len(value_269.cells)
                                    value_271 = int(value_270) & ((1 << 64) - 1)
                                    value_272 = float(value_271)
                                    value_273 = value_267 < value_272
                                    value_274 = value_273
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_274:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_275 = local_t2p_l24800_16d80662e0_26
                                            if value_275 is None:
                                                raise PortableFault(1, None)
                                            value_276 = value_275.get()
                                            value_277 = local_t2p_l24821_ab3834be95_265
                                            value_278 = value_277
                                            if math.isnan(value_278):
                                                value_278 = 0
                                            elif math.isinf(value_278):
                                                value_278 = ((1 << 64) - 1) if value_278 > 0 else 0
                                            else:
                                                value_278 = int(value_278)
                                            value_279 = int(value_278) & ((1 << 64) - 1)
                                            if value_279 < 0 or value_279 >= len(value_276.cells):
                                                raise PortableFault(1, None)
                                            value_280 = value_276.cells[value_279].get()
                                            local_t2p_l24822_f43ab013d6_280 = value_280
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_282 = local_t2p_l24822_f43ab013d6_280
                                            value_283 = value_282 == "Response"
                                            if value_283:
                                                value_285 = local_t2p_l24822_f43ab013d6_280
                                                value_286 = _Cell(value_285)
                                                _stmt_stack[-1].append(value_286)
                                                value_287 = unit_b6ca6f9f2f50.fn_t2p_rt_node_fetch_ts_jsNodeFetchBinding__0234065633(state, value_286)
                                                _stmt_stack[-1].append(value_287)
                                                value_284 = value_287
                                            else:
                                                value_288 = local_t2p_l24822_f43ab013d6_280
                                                value_289 = value_288 == "Uint8Array"
                                                if value_289:
                                                    value_291 = unit_cda52676dcd1.fn_t2p_rt_node_web_crypto_ts_jsNodeUint8Arr_1a7deb9ec8(state)
                                                    _stmt_stack[-1].append(value_291)
                                                    value_290 = value_291
                                                else:
                                                    value_292 = local_t2p_l24822_f43ab013d6_280
                                                    value_293 = _Cell(value_292)
                                                    _stmt_stack[-1].append(value_293)
                                                    value_294 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, value_293)
                                                    _stmt_stack[-1].append(value_294)
                                                    value_290 = value_294
                                                value_284 = value_290
                                            local_t2p_l24823_45613391f0_294 = value_284
                                            _roots.scopes[-1].append(local_t2p_l24823_45613391f0_294)
                                        with _roots.heap.statement_context:
                                            value_296 = local_t2p_l24803_3ba21a7f8d_74
                                            if value_296.tag != 7:
                                                raise PortableFault(1, None)
                                            value_297 = value_296._read(0)
                                            _stmt_stack[-1].append(value_297)
                                            value_298 = _Cell(value_297)
                                            _stmt_stack[-1].append(value_298)
                                            value_299 = local_t2p_l24822_f43ab013d6_280
                                            value_300 = _Cell(value_299)
                                            _stmt_stack[-1].append(value_300)
                                            value_301 = local_t2p_l24823_45613391f0_294
                                            value_302 = _storage._copy_722c8d56560652(value_301, False)
                                            _stmt_stack[-1].append(value_302)
                                            value_303 = _Cell(value_302)
                                            _stmt_stack[-1].append(value_303)
                                            value_304 = _Cell(False)
                                            _stmt_stack[-1].append(value_304)
                                            value_305 = _Cell(True)
                                            _stmt_stack[-1].append(value_305)
                                            value_306 = _Cell(True)
                                            _stmt_stack[-1].append(value_306)
                                            value_307 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_298, value_300, value_303, value_304, value_305, value_306)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_308 = local_t2p_l24821_ab3834be95_265
                                        value_309 = value_308 + 1.0
                                        local_t2p_l24821_ab3834be95_265 = value_309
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
                value_310 = local_t2p_l24794_8961fe7c18_1.get()
                _stmt_stack[-1].append(value_310)
                value_311 = _storage._read_tag_722c8d56560652(value_310, _roots.operands[-1])
                value_312 = value_311 != 0
                if value_312:
                    _stmt_stack.append([])
                    try:
                        value_313 = local_t2p_l24803_3ba21a7f8d_74
                        value_314 = _storage._copy_722c8d56560652(value_313, False)
                        _stmt_stack[-1].append(value_314)
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = _Cell("setTimeout")
                        _stmt_stack[-1].append(value_316)
                        value_317 = local_t2p_l24794_8961fe7c18_1.get()
                        _stmt_stack[-1].append(value_317)
                        value_318 = _storage._copy_722c8d56560652(value_317, False)
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_315, value_316, value_319)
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
                        value_321 = local_t2p_l24803_3ba21a7f8d_74
                        value_322 = _storage._copy_722c8d56560652(value_321, False)
                        _stmt_stack[-1].append(value_322)
                        value_323 = _Cell(value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = _Cell("clearTimeout")
                        _stmt_stack[-1].append(value_324)
                        value_325 = local_t2p_l24795_39e1257367_2.get()
                        _stmt_stack[-1].append(value_325)
                        value_326 = _storage._copy_722c8d56560652(value_325, False)
                        _stmt_stack[-1].append(value_326)
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_323, value_324, value_327)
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
                value_329 = local_t2p_l24803_3ba21a7f8d_74
                value_330 = _storage._copy_722c8d56560652(value_329, False)
                _stmt_stack[-1].append(value_330)
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell("globalThis")
                _stmt_stack[-1].append(value_332)
                value_333 = local_t2p_l24803_3ba21a7f8d_74
                value_334 = _storage._copy_722c8d56560652(value_333, False)
                _stmt_stack[-1].append(value_334)
                value_335 = _Cell(value_334)
                _stmt_stack[-1].append(value_335)
                value_336 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_331, value_332, value_335)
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
                value_337 = local_t2p_l24803_3ba21a7f8d_74
                value_338 = _storage._copy_722c8d56560652(value_337, False)
                _stmt_stack[-1].append(value_338)
                value_339 = _Cell(value_338)
                _stmt_stack[-1].append(value_339)
                value_340 = _Cell("process")
                _stmt_stack[-1].append(value_340)
                value_341 = local_t2p_l24806_05b5ece089_92
                value_342 = _storage._copy_722c8d56560652(value_341, False)
                _stmt_stack[-1].append(value_342)
                value_343 = _Cell(value_342)
                _stmt_stack[-1].append(value_343)
                value_344 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_339, value_340, value_343)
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
                value_345 = local_t2p_l24803_3ba21a7f8d_74
                value_346 = _storage._copy_722c8d56560652(value_345, False)
                _stmt_stack[-1].append(value_346)
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = _Cell("URL")
                _stmt_stack[-1].append(value_348)
                value_349 = local_t2p_l24809_144c35c2cf_101
                if value_349 is None:
                    raise PortableFault(1, None)
                value_350 = value_349.get()
                _stmt_stack[-1].append(value_350)
                value_351 = (value_350._fields[0].get() if value_350._addressed & (1 << 0) else value_350._fields[0])
                _stmt_stack[-1].append(value_351)
                value_352 = _storage._copy_722c8d56560652(value_351, False)
                _stmt_stack[-1].append(value_352)
                value_353 = _Cell(value_352)
                _stmt_stack[-1].append(value_353)
                value_354 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_347, value_348, value_353)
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
                value_355 = local_t2p_l24803_3ba21a7f8d_74
                value_356 = _storage._copy_722c8d56560652(value_355, False)
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = _Cell("NaN")
                _stmt_stack[-1].append(value_358)
                if 0.0 == 0.0:
                    value_359 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_359 = 0.0 / 0.0
                value_360 = _Cell(value_359)
                _stmt_stack[-1].append(value_360)
                value_361 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = _Cell(value_361)
                _stmt_stack[-1].append(value_362)
                value_363 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_357, value_358, value_362)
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
                value_364 = local_t2p_l24803_3ba21a7f8d_74
                value_365 = _storage._copy_722c8d56560652(value_364, False)
                _stmt_stack[-1].append(value_365)
                value_366 = _Cell(value_365)
                _stmt_stack[-1].append(value_366)
                value_367 = _Cell("Infinity")
                _stmt_stack[-1].append(value_367)
                if 0.0 == 0.0:
                    value_368 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_368 = 1.0 / 0.0
                value_369 = _Cell(value_368)
                _stmt_stack[-1].append(value_369)
                value_370 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_369)
                _stmt_stack[-1].append(value_370)
                value_371 = _Cell(value_370)
                _stmt_stack[-1].append(value_371)
                value_372 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_366, value_367, value_371)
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
                value_373 = local_t2p_l24805_607dd1306d_88
                value_374 = _storage._copy_722c8d56560652(value_373, False)
                _stmt_stack[-1].append(value_374)
                value_375 = _Cell(value_374)
                _stmt_stack[-1].append(value_375)
                value_376 = _Cell("getAppPath")
                _stmt_stack[-1].append(value_376)
                value_377 = _Cell("getAppPath")
                _stmt_stack[-1].append(value_377)
                value_378 = local_t2p_l24793_18a48ca3a5_0.get()
                _stmt_stack[-1].append(value_378)
                value_379 = _Cell(value_378)
                _stmt_stack[-1].append(value_379)
                def value_380(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_381 = capture0.get()
                        value_382 = _Cell(value_381)
                        return value_380(value_382)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7), (state, capture0,))
                value_383 = _roots.keep(value_380(value_379))
                value_384 = _Cell(value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_377, value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_375, value_376, value_386)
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
                value_388 = _Cell("BrowserWindow")
                _stmt_stack[-1].append(value_388)
                value_389 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, value_388)
                _stmt_stack[-1].append(value_389)
                local_t2p_l24824_3183abefd0_389 = value_389
                _roots.scopes[-1].append(local_t2p_l24824_3183abefd0_389)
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
                value_391 = local_t2p_l24816_66c8bb2692_152
                value_392 = _storage._copy_d3a5a68f08cd9b(value_391, False)
                _stmt_stack[-1].append(value_392)
                value_393 = _Cell(value_392)
                _stmt_stack[-1].append(value_393)
                value_394 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec(state, value_393)
                _stmt_stack[-1].append(value_394)
                local_t2p_l24825_846d51842a_394 = value_394
                _roots.scopes[-1].append(local_t2p_l24825_846d51842a_394)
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
                value_396 = local_t2p_l24824_3183abefd0_389
                if value_396 is None:
                    raise PortableFault(1, None)
                value_397 = value_396.get()
                _stmt_stack[-1].append(value_397)
                value_398 = (value_397._fields[0].get() if value_397._addressed & (1 << 0) else value_397._fields[0])
                value_399 = _Cell(value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = local_t2p_l24824_3183abefd0_389
                if value_400 is None:
                    raise PortableFault(1, None)
                value_401 = value_400.get()
                _stmt_stack[-1].append(value_401)
                value_402 = (value_401._fields[1].get() if value_401._addressed & (1 << 1) else value_401._fields[1])
                value_403 = _Cell(value_402)
                _stmt_stack[-1].append(value_403)
                def value_404():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_404()
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3), (state, ))
                value_405 = _roots.keep(value_404())
                value_406 = _Cell(value_405)
                _stmt_stack[-1].append(value_406)
                value_407 = local_t2p_l24819_87c5d388f1_223
                value_408 = _Cell(value_407)
                _stmt_stack[-1].append(value_408)
                def value_409(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_410 = capture0.get()
                        value_411 = _Cell(value_410)
                        return value_409(value_411)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa), (state, capture0,))
                value_412 = _roots.keep(value_409(value_408))
                value_413 = _Cell(value_412)
                _stmt_stack[-1].append(value_413)
                value_414 = local_t2p_l24824_3183abefd0_389
                if value_414 is None:
                    raise PortableFault(1, None)
                value_415 = value_414.get()
                _stmt_stack[-1].append(value_415)
                value_416 = (value_415._fields[2].get() if value_415._addressed & (1 << 2) else value_415._fields[2])
                value_417 = _Cell(value_416)
                _stmt_stack[-1].append(value_417)
                value_418 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_399, value_403, value_406, value_413, value_417)
                _stmt_stack[-1].append(value_418)
                local_t2p_l24826_1c1fcb72af_418 = value_418
                _roots.scopes[-1].append(local_t2p_l24826_1c1fcb72af_418)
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
                value_420 = local_t2p_l24826_1c1fcb72af_418
                value_421 = _storage._read_tag_722c8d56560652(value_420, _roots.operands[-1])
                value_422 = value_421 == 7
                if value_422:
                    _stmt_stack.append([])
                    try:
                        value_423 = local_t2p_l24826_1c1fcb72af_418
                        if value_423.tag != 7:
                            raise PortableFault(1, None)
                        value_424 = value_423._read(0)
                        _stmt_stack[-1].append(value_424)
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        value_426 = _Cell("prototype")
                        _stmt_stack[-1].append(value_426)
                        value_427 = local_t2p_l24825_846d51842a_394
                        value_428 = _storage._copy_722c8d56560652(value_427, False)
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell(value_428)
                        _stmt_stack[-1].append(value_429)
                        value_430 = _Cell(False)
                        _stmt_stack[-1].append(value_430)
                        value_431 = _Cell(False)
                        _stmt_stack[-1].append(value_431)
                        value_432 = _Cell(False)
                        _stmt_stack[-1].append(value_432)
                        value_433 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_425, value_426, value_429, value_430, value_431, value_432)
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
                value_434 = local_t2p_l24825_846d51842a_394
                value_435 = _storage._copy_722c8d56560652(value_434, False)
                _stmt_stack[-1].append(value_435)
                value_436 = _Cell(value_435)
                _stmt_stack[-1].append(value_436)
                value_437 = _Cell("constructor")
                _stmt_stack[-1].append(value_437)
                value_438 = local_t2p_l24826_1c1fcb72af_418
                value_439 = _storage._copy_722c8d56560652(value_438, False)
                _stmt_stack[-1].append(value_439)
                value_440 = _Cell(value_439)
                _stmt_stack[-1].append(value_440)
                value_441 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_436, value_437, value_440)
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
                value_442 = None
                try:
                    value_444 = local_t2p_l24819_87c5d388f1_223
                    if value_444 is None:
                        raise PortableFault(1, None)
                    value_445 = value_444.get()
                    value_443 = value_445
                except PortableFault as value_446:
                    value_442 = value_446
                    value_443 = None
                value_447 = local_t2p_l24826_1c1fcb72af_418
                value_448 = _storage._copy_722c8d56560652(value_447, False)
                if value_442 is not None:
                    raise value_442
                value_443._cell(2).value = _storage._store_722c8d56560652(value_443._cell(2).value, value_448)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_449 = local_t2p_l24819_87c5d388f1_223
                _roots.operands[0].append(value_449)
                return value_449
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

def fn_t2p_rt_electron_main_ts_jsElectronMainSt_1b25fb540d(state, local_t2p_l24827_5049cb1f44_0, local_t2p_l24828_c6c124b86e_1):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainSt_1b25fb540d"
    with state._heap.frame(state, (local_t2p_l24827_5049cb1f44_0, local_t2p_l24828_c6c124b86e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24827_5049cb1f44_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24828_c6c124b86e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735(state, capture0)
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba(state, value_4, value_11)
                _stmt_stack[-1].append(value_12)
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

def fn_t2p_rt_electron_main_ts_jsElectronMainAt_cbc7641560(state, local_t2p_l24829_1a493b5320_0, local_t2p_l24830_82bc0bd2d4_1, local_t2p_l24831_93980a463c_2) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainAt_cbc7641560"
    with state._heap.frame(state, (local_t2p_l24829_1a493b5320_0, local_t2p_l24830_82bc0bd2d4_1, local_t2p_l24831_93980a463c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24830_82bc0bd2d4_1.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[8].get() if value_5._addressed & (1 << 8) else value_5._fields[8])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l24831_93980a463c_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_7.capacity
                try:
                    value_7.cells.append(_Cell(value_8))
                    value_10 = len(value_7.cells)
                    value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
                    if value_7.capacity != value_9:
                        value_7.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028(state, local_t2p_l24832_b0357a608d_0, local_t2p_l24833_4902dcf20b_1, local_t2p_l24834_0070be2340_2, local_t2p_l24835_1e2a9030ab_3) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028, unit_c790a5ee1f15
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028:
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028 = True
    with state._heap.frame(state, (local_t2p_l24832_b0357a608d_0, local_t2p_l24833_4902dcf20b_1, local_t2p_l24834_0070be2340_2, local_t2p_l24835_1e2a9030ab_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24832_b0357a608d_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l24834_0070be2340_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l24835_1e2a9030ab_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l24833_4902dcf20b_1.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l24833_4902dcf20b_1.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2(state, value_8, value_10, value_12, value_17, value_22)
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

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9(state, local_t2p_l24836_51455e2e1d_0, local_t2p_l24837_2afb17664d_1) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9, unit_583df7cec974, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9 = True
    with state._heap.frame(state, (local_t2p_l24836_51455e2e1d_0, local_t2p_l24837_2afb17664d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24837_2afb17664d_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
                if value_5:
                    _stmt_stack.append([])
                    try:
                        raise _Return(None)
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
                value_6 = None
                try:
                    value_8 = local_t2p_l24837_2afb17664d_1.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_11 = local_t2p_l24836_51455e2e1d_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[22].get() if value_12._addressed & (1 << 22) else value_12._fields[22])
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._read_tag_d3a5a68f08cd9b(value_13, _roots.operands[-1])
                value_15 = value_14 == 1
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l24836_51455e2e1d_0.get()
                                    _stmt_stack[-1].append(value_18)
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = (value_19._fields[22].get() if value_19._addressed & (1 << 22) else value_19._fields[22])
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _storage._copy_d3a5a68f08cd9b(value_20, False)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = local_t2p_l24837_2afb17664d_1.get()
                                    _stmt_stack[-1].append(value_23)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("closed")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269(state, value_22, value_27, value_28)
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
                            except _Thrown as value_17:
                                raise
                        except BaseException as value_17:
                            value_16 = value_17
                        if not isinstance(value_16, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_16):
                                    _stmt_stack.append([])
                                    try:
                                        value_30 = local_t2p_l24836_51455e2e1d_0.get()
                                        _stmt_stack[-1].append(value_30)
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = (value_31._fields[22].get() if value_31._addressed & (1 << 22) else value_31._fields[22])
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _storage._copy_d3a5a68f08cd9b(value_32, False)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l24837_2afb17664d_1.get()
                                        _stmt_stack[-1].append(value_35)
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _storage._copy_722c8d56560652(value_37, False)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_e21e0aa7ae(state, value_34, value_39)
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
                                        def value_41():
                                            try:
                                                local_t2p_l24838_f4ad3dfd9e_41 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_43 = local_t2p_l24838_f4ad3dfd9e_41
                                                        value_44 = local_t2p_l24836_51455e2e1d_0.get()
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
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_52:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_53 = local_t2p_l24836_51455e2e1d_0.get()
                                                            _stmt_stack[-1].append(value_53)
                                                            if value_53 is None:
                                                                raise PortableFault(1, None)
                                                            value_54 = value_53.get()
                                                            _stmt_stack[-1].append(value_54)
                                                            value_55 = (value_54._fields[8].get() if value_54._addressed & (1 << 8) else value_54._fields[8])
                                                            _stmt_stack[-1].append(value_55)
                                                            if value_55 is None:
                                                                raise PortableFault(1, None)
                                                            value_56 = value_55.get()
                                                            _stmt_stack[-1].append(value_56)
                                                            value_57 = local_t2p_l24838_f4ad3dfd9e_41
                                                            value_58 = value_57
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
                                                            _stmt_stack[-1].append(value_60)
                                                            if value_60 is None:
                                                                raise PortableFault(1, None)
                                                            value_61 = value_60.get()
                                                            _stmt_stack[-1].append(value_61)
                                                            value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                                            _stmt_stack[-1].append(value_62)
                                                            value_63 = _storage._copy_722c8d56560652(value_62, False)
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = local_t2p_l24837_2afb17664d_1.get()
                                                            _stmt_stack[-1].append(value_65)
                                                            if value_65 is None:
                                                                raise PortableFault(1, None)
                                                            value_66 = value_65.get()
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = _storage._copy_722c8d56560652(value_67, False)
                                                            _stmt_stack[-1].append(value_68)
                                                            value_69 = _Cell(value_68)
                                                            _stmt_stack[-1].append(value_69)
                                                            value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_64, value_69)
                                                            if value_70:
                                                                with _roots.heap.statement_context:
                                                                    try:
                                                                        value_71 = local_t2p_l24838_f4ad3dfd9e_41
                                                                        local_t2p_l24839_e65bfdc548_71 = value_71
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_73 = local_t2p_l24839_e65bfdc548_71
                                                                                value_74 = value_73 + 1.0
                                                                                value_75 = local_t2p_l24836_51455e2e1d_0.get()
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
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            if not value_83:
                                                                                break
                                                                            try:
                                                                                try:
                                                                                    value_84 = None
                                                                                    try:
                                                                                        value_86 = local_t2p_l24836_51455e2e1d_0.get()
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
                                                                                    value_91 = local_t2p_l24839_e65bfdc548_71
                                                                                    value_92 = value_91
                                                                                    if math.isnan(value_92):
                                                                                        value_92 = 0
                                                                                    elif math.isinf(value_92):
                                                                                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                                                                    else:
                                                                                        value_92 = int(value_92)
                                                                                    value_93 = int(value_92) & ((1 << 64) - 1)
                                                                                    value_94 = local_t2p_l24836_51455e2e1d_0.get()
                                                                                    if value_94 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_95 = value_94.get()
                                                                                    value_96 = (value_95._fields[8].get() if value_95._addressed & (1 << 8) else value_95._fields[8])
                                                                                    if value_96 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_97 = value_96.get()
                                                                                    value_98 = local_t2p_l24839_e65bfdc548_71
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
                                                                                    value_103 = local_t2p_l24839_e65bfdc548_71
                                                                                    value_104 = value_103 + 1.0
                                                                                    local_t2p_l24839_e65bfdc548_71 = value_104
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            except _Continue:
                                                                                continue
                                                                            except _Break:
                                                                                break
                                                                with _roots.heap.statement_context:
                                                                    value_105 = local_t2p_l24836_51455e2e1d_0.get()
                                                                    _stmt_stack[-1].append(value_105)
                                                                    if value_105 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_106 = value_105.get()
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = (value_106._fields[8].get() if value_106._addressed & (1 << 8) else value_106._fields[8])
                                                                    _stmt_stack[-1].append(value_107)
                                                                    if value_107 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_108 = value_107.get()
                                                                    _stmt_stack[-1].append(value_108)
                                                                    value_109 = len(value_108.cells)
                                                                    value_110 = int(value_109) & ((1 << 64) - 1)
                                                                    value_111 = value_110 > 0
                                                                    if value_111:
                                                                        with _roots.heap.statement_context:
                                                                            value_112 = local_t2p_l24836_51455e2e1d_0.get()
                                                                            _stmt_stack[-1].append(value_112)
                                                                            if value_112 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_113 = value_112.get()
                                                                            _stmt_stack[-1].append(value_113)
                                                                            value_114 = (value_113._fields[8].get() if value_113._addressed & (1 << 8) else value_113._fields[8])
                                                                            _stmt_stack[-1].append(value_114)
                                                                            value_115 = local_t2p_l24836_51455e2e1d_0.get()
                                                                            _stmt_stack[-1].append(value_115)
                                                                            if value_115 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_116 = value_115.get()
                                                                            _stmt_stack[-1].append(value_116)
                                                                            value_117 = (value_116._fields[8].get() if value_116._addressed & (1 << 8) else value_116._fields[8])
                                                                            _stmt_stack[-1].append(value_117)
                                                                            if value_117 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_118 = value_117.get()
                                                                            _stmt_stack[-1].append(value_118)
                                                                            value_119 = len(value_118.cells)
                                                                            value_120 = int(value_119) & ((1 << 64) - 1)
                                                                            value_121 = value_120 - 1
                                                                            value_122 = int(value_121) & ((1 << 64) - 1)
                                                                            if value_114 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_123 = value_114.get()
                                                                            _stmt_stack[-1].append(value_123)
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
                                                            value_125 = local_t2p_l24838_f4ad3dfd9e_41
                                                            value_126 = value_125 + 1.0
                                                            local_t2p_l24838_f4ad3dfd9e_41 = value_126
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_41()
                            except BaseException as value_17:
                                value_16 = value_17
                        if value_16 is not None:
                            raise value_16
                    _stmt_stack.append([])
                    try:
                        raise _Return(None)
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
            _stmt_stack.append([])
            try:
                value_127 = local_t2p_l24836_51455e2e1d_0.get()
                _stmt_stack[-1].append(value_127)
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127.get()
                _stmt_stack[-1].append(value_128)
                value_129 = (value_128._fields[5].get() if value_128._addressed & (1 << 5) else value_128._fields[5])
                _stmt_stack[-1].append(value_129)
                if value_129 is None:
                    raise PortableFault(1, None)
                value_130 = value_129.get()
                _stmt_stack[-1].append(value_130)
                value_131 = (value_130._fields[0].get() if value_130._addressed & (1 << 0) else value_130._fields[0])
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l24837_2afb17664d_1.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                def value_134(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80(state, capture0)
                    def clone():
                        value_135 = capture0.get()
                        value_136 = _Cell(value_135)
                        return value_134(value_136)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80), (state, capture0,))
                value_137 = _roots.keep(value_134(value_133))
                if value_131 is None:
                    raise PortableFault(1, None)
                value_138 = value_131.invoke(value_137)
                _stmt_stack[-1].append(value_138)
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

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8(state, local_t2p_l24840_c77af776bf_0, local_t2p_l24841_f7a3a78bfa_1, local_t2p_l24842_11067304c6_2) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8, unit_583df7cec974
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8 = True
    with state._heap.frame(state, (local_t2p_l24840_c77af776bf_0, local_t2p_l24841_f7a3a78bfa_1, local_t2p_l24842_11067304c6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24840_c77af776bf_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[23].get() if value_5._addressed & (1 << 23) else value_5._fields[23])
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l24841_f7a3a78bfa_1.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
                    value_11 = not (value_10)
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l24840_c77af776bf_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[22].get() if value_13._addressed & (1 << 22) else value_13._fields[22])
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_d3a5a68f08cd9b(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l24841_f7a3a78bfa_1.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l24842_11067304c6_2.get()
                        if value_22:
                            value_23 = "enter-full-screen"
                        else:
                            value_23 = "leave-full-screen"
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269(state, value_16, value_21, value_24)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3 = False
def fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3(state, local_t2p_l24843_891c9164a6_0) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3"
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
    with state._heap.frame(state, (local_t2p_l24843_891c9164a6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[23].get() if value_3._addressed & (1 << 23) else value_3._fields[23])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        raise _Return(None)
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
                value_6 = None
                try:
                    value_8 = local_t2p_l24843_891c9164a6_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l24843_891c9164a6_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                with _roots.heap.scope_context:
                    try:
                        value_16 = _Vector([], 0)
                        local_t2p_l24844_2dcd6edb3e_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l24844_2dcd6edb3e_16)
                    value_19 = value_18
                if value_11 is not None:
                    raise value_11
                value_12._cell(8).value = value_19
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
                value_20 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[19].get() if value_21._addressed & (1 << 19) else value_21._fields[19])
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a2eb108baab0.fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_dbafe8c7d4(state, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l24845_1b1d6bb6c1_24 = value_24
                _roots.scopes[-1].append(local_t2p_l24845_1b1d6bb6c1_24)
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
                value_26 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[18].get() if value_27._addressed & (1 << 18) else value_27._fields[18])
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_49a5e03ff7(state, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l24846_7f9a0434ba_30 = _roots.bind(_Cell(value_30))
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
                value_32 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[17].get() if value_33._addressed & (1 << 17) else value_33._fields[17])
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_6cd19567df97.fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b(state, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l24847_d5fd071d50_36 = _roots.bind(_Cell(value_36))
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
                value_38 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _stmt_stack[-1].append(value_39)
                value_40 = (value_39._fields[20].get() if value_39._addressed & (1 << 20) else value_39._fields[20])
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_0b3ca18efdac.fn_t2p_rt_electron_theme_ts_jsElectronTheme_b769d004e5(state, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l24848_f402a253f2_42 = _roots.bind(_Cell(value_42))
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
                value_44 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[12].get() if value_45._addressed & (1 << 12) else value_45._fields[12])
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_3d3b7cf4586c.fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef(state, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l24849_a97e065944_48 = _roots.bind(_Cell(value_48))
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
                value_50 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_50)
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = (value_51._fields[13].get() if value_51._addressed & (1 << 13) else value_51._fields[13])
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_3eb77e304436.fn_t2p_rt_electron_media_preferences_ts_jsM_8b5a0fc3ca(state, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l24850_e7da996ed0_54 = _roots.bind(_Cell(value_54))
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
                value_56 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _stmt_stack[-1].append(value_57)
                value_58 = (value_57._fields[11].get() if value_57._addressed & (1 << 11) else value_57._fields[11])
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_d31aac0c3202.fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0(state, value_59)
                _stmt_stack[-1].append(value_60)
                local_t2p_l24851_c6d641b545_60 = _roots.bind(_Cell(value_60))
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
                value_62 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = (value_63._fields[14].get() if value_63._addressed & (1 << 14) else value_63._fields[14])
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_4af26af0e95d.fn_t2p_rt_electron_shell_ts_jsElectronShell_eb294747f4(state, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l24852_74dfb00491_66 = _roots.bind(_Cell(value_66))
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
                value_68 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[22].get() if value_69._addressed & (1 << 22) else value_69._fields[22])
                _stmt_stack[-1].append(value_70)
                value_71 = _storage._copy_d3a5a68f08cd9b(value_70, False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_ea18daa1e5(state, value_72)
                _stmt_stack[-1].append(value_73)
                local_t2p_l24853_79d442d2c6_73 = _roots.bind(_Cell(value_73))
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
                value_75 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _stmt_stack[-1].append(value_76)
                value_77 = (value_76._fields[6].get() if value_76._addressed & (1 << 6) else value_76._fields[6])
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMainRet_8e18163d79(state, value_78)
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
                value_80 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[9].get() if value_81._addressed & (1 << 9) else value_81._fields[9])
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_99ce90b43d1a.fn_t2p_rt_electron_clipboard_ts_jsElectronC_0dcbf53233(state, value_83)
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
                value_85 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_85)
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _stmt_stack[-1].append(value_86)
                value_87 = (value_86._fields[10].get() if value_86._addressed & (1 << 10) else value_86._fields[10])
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_7b538c3c2577.fn_t2p_rt_electron_dialog_ts_jsElectronDial_2bb13bbb8b(state, value_88)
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
                value_90 = local_t2p_l24843_891c9164a6_0.get()
                _stmt_stack[-1].append(value_90)
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90.get()
                _stmt_stack[-1].append(value_91)
                value_92 = (value_91._fields[16].get() if value_91._addressed & (1 << 16) else value_91._fields[16])
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b(state, value_93)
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
                value_95 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_97 = local_t2p_l24845_1b1d6bb6c1_24
                            if value_97 is None:
                                raise PortableFault(1, None)
                            value_98 = value_97.invoke()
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
                    except _Thrown as value_96:
                        raise
                except BaseException as value_96:
                    value_95 = value_96
                if not isinstance(value_95, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_95):
                            with _roots.heap.statement_context:
                                value_99 = None
                                try:
                                    try:
                                        def value_101():
                                            _stmt_stack.append([])
                                            try:
                                                value_102 = local_t2p_l24846_7f9a0434ba_30.get()
                                                _stmt_stack[-1].append(value_102)
                                                if value_102 is None:
                                                    raise PortableFault(1, None)
                                                value_103 = value_102.invoke()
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
                                                    value_105 = None
                                                    try:
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_107 = local_t2p_l24847_d5fd071d50_36.get()
                                                                _stmt_stack[-1].append(value_107)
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
                                                                    value_109 = None
                                                                    try:
                                                                        try:
                                                                            with _roots.heap.statement_context:
                                                                                value_111 = local_t2p_l24848_f402a253f2_42.get()
                                                                                _stmt_stack[-1].append(value_111)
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
                                                                                    value_113 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_115():
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_116 = local_t2p_l24849_a97e065944_48.get()
                                                                                                    _stmt_stack[-1].append(value_116)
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
                                                                                                        value_119 = None
                                                                                                        try:
                                                                                                            try:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_121 = local_t2p_l24850_e7da996ed0_54.get()
                                                                                                                    _stmt_stack[-1].append(value_121)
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
                                                                                                                        value_123 = None
                                                                                                                        try:
                                                                                                                            try:
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_125 = local_t2p_l24851_c6d641b545_60.get()
                                                                                                                                    _stmt_stack[-1].append(value_125)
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
                                                                                                                                        value_127 = None
                                                                                                                                        try:
                                                                                                                                            try:
                                                                                                                                                def value_129():
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        value_130 = local_t2p_l24852_74dfb00491_66.get()
                                                                                                                                                        _stmt_stack[-1].append(value_130)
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
                                                                                                                                                            value_133 = local_t2p_l24853_79d442d2c6_73.get()
                                                                                                                                                            _stmt_stack[-1].append(value_133)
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

def fn_t2p_rt_electron_main_ts_t2p_static_fn_40_330be6fe1a(state, local_t2p_l24854_f61d110f0a_0, local_t2p_l24855_9023c63e27_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_40_330be6fe1a"
    with state._heap.frame(state, (local_t2p_l24854_f61d110f0a_0, local_t2p_l24855_9023c63e27_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24854_f61d110f0a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24855_9023c63e27_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba(state, value_4, value_6)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8(state, local_t2p_l24856_f73faab60c_0, local_t2p_l24857_d3fae513a3_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8 = True
    with state._heap.frame(state, (local_t2p_l24856_f73faab60c_0, local_t2p_l24857_d3fae513a3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l24856_f73faab60c_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        def value_5(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_electron_main_ts_t2p_static_fn_40_330be6fe1a(state, capture0, _Cell(argument1))
                            def clone():
                                value_6 = capture0.get()
                                value_7 = _Cell(value_6)
                                return value_5(value_7)
                            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_40_330be6fe1a, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_40_330be6fe1a), (state, capture0,))
                        value_8 = _roots.keep(value_5(value_4))
                        value_9 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(value_8))
                        local_t2p_l24858_59e76f036d_9 = _roots.bind(_Cell(value_9))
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
                    value_11 = _roots.keep(local_t2p_l24858_59e76f036d_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l24859_6227de7cfd_14 = value_14
                _roots.scopes[-1].append(local_t2p_l24859_6227de7cfd_14)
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
                value_16 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l24857_d3fae513a3_1.get()
                            _stmt_stack[-1].append(value_18)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.invoke()
                            _stmt_stack[-1].append(value_19)
                            raise _Return(value_19)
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
                    except _Thrown as value_17:
                        raise
                except BaseException as value_17:
                    value_16 = value_17
                if not isinstance(value_16, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_16):
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l24859_6227de7cfd_14
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, value_21)
                                _stmt_stack[-1].append(value_22)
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
                    except BaseException as value_17:
                        value_16 = value_17
                if value_16 is not None:
                    raise value_16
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

def fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8(state, local_t2p_l24860_4da40d1ec8_0, local_t2p_l24861_e54acf70a1_1, local_t2p_l24862_039aeb02f7_2) -> bool:
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8"
    with state._heap.frame(state, (local_t2p_l24860_4da40d1ec8_0, local_t2p_l24861_e54acf70a1_1, local_t2p_l24862_039aeb02f7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24862_039aeb02f7_2.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l24860_4da40d1ec8_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[7].get() if value_9._addressed & (1 << 7) else value_9._fields[7])
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l24861_e54acf70a1_1.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _storage._copy_722c8d56560652(value_13, False)
                    _stmt_stack[-1].append(value_14)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_15 = value_12.invoke(value_14)
                    value_7 = value_15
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27(state, local_t2p_l24863_0343f1bdc5_0, local_t2p_l24864_a76fa5c04a_1, local_t2p_l24865_58122f4746_2, local_t2p_l24866_1df4d2cfdc_3):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27 = True
    with state._heap.frame(state, (local_t2p_l24863_0343f1bdc5_0, local_t2p_l24864_a76fa5c04a_1, local_t2p_l24865_58122f4746_2, local_t2p_l24866_1df4d2cfdc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24865_58122f4746_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l24863_0343f1bdc5_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_10)
                value_12 = not (value_11)
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l24866_1df4d2cfdc_3.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(0.0)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell("event")
                    _stmt_stack[-1].append(value_19)
                    value_20 = fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09(state, value_18, value_19)
                    value_21 = value_20 != "closed"
                    value_13 = value_21
                value_22 = value_13
                if not value_13:
                    value_23 = local_t2p_l24866_1df4d2cfdc_3.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(1.0)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_27)
                    value_29 = not (value_28)
                    value_22 = value_29
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("t2p: BrowserWindow event selection needs its original protocol")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        _roots.operands[0].append(value_31)
                        return value_31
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
                value_32 = local_t2p_l24864_a76fa5c04a_1.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[5].get() if value_33._addressed & (1 << 5) else value_33._fields[5])
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l24866_1df4d2cfdc_3.get()
                _stmt_stack[-1].append(value_36)
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = 1.0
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
                _stmt_stack[-1].append(value_40)
                value_41 = _storage._copy_722c8d56560652(value_40, False)
                _stmt_stack[-1].append(value_41)
                value_42 = value_35.capacity
                try:
                    value_35.cells.append(_Cell(value_41))
                    value_43 = len(value_35.cells)
                    value_35.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                    if value_35.capacity != value_42:
                        value_35.owner = object()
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
            try:
                value_44 = local_t2p_l24863_0343f1bdc5_0.get()
                value_45 = _storage._copy_722c8d56560652(value_44, False)
                _roots.operands[0].append(value_45)
                return value_45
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17(state, local_t2p_l24867_2be7281178_0, local_t2p_l24868_d6b5c33357_1, local_t2p_l24869_e0cfc9e4ef_2, local_t2p_l24870_8380bc0463_3, local_t2p_l24871_fdfd197fa5_4):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17 = True
    with state._heap.frame(state, (local_t2p_l24867_2be7281178_0, local_t2p_l24868_d6b5c33357_1, local_t2p_l24869_e0cfc9e4ef_2, local_t2p_l24870_8380bc0463_3, local_t2p_l24871_fdfd197fa5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24870_8380bc0463_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l24869_e0cfc9e4ef_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_8, value_11)
                value_13 = not (value_12)
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l24871_fdfd197fa5_4.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = len(value_16.cells)
                    value_18 = int(value_17) & ((1 << 64) - 1)
                    value_19 = float(value_18)
                    value_20 = value_19 != 1.0
                    value_14 = value_20
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("t2p: BrowserWindow.loadFile receiver/options need admission")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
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
                value_23 = local_t2p_l24867_2be7281178_0.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[7].get() if value_24._addressed & (1 << 7) else value_24._fields[7])
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l24868_d6b5c33357_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l24871_fdfd197fa5_4.get()
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = 0.0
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
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("loadFile")
                _stmt_stack[-1].append(value_37)
                value_38 = fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09(state, value_36, value_37)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_39 = value_27.invoke(value_29, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5(state, local_t2p_l24872_54df1a64be_0, local_t2p_l24873_9efbe423e6_1, local_t2p_l24874_80d435bd97_2, local_t2p_l24875_592131eb9b_3):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5 = True
    with state._heap.frame(state, (local_t2p_l24872_54df1a64be_0, local_t2p_l24873_9efbe423e6_1, local_t2p_l24874_80d435bd97_2, local_t2p_l24875_592131eb9b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24872_54df1a64be_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24873_9efbe423e6_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_12 = value_9.invoke(value_11)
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
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_13)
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5(state, local_t2p_l24876_f5d4c0eef3_0, local_t2p_l24877_51b471aa08_1, local_t2p_l24878_a25a9b50f2_2, local_t2p_l24879_93692a2265_3):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5 = True
    with state._heap.frame(state, (local_t2p_l24876_f5d4c0eef3_0, local_t2p_l24877_51b471aa08_1, local_t2p_l24878_a25a9b50f2_2, local_t2p_l24879_93692a2265_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24876_f5d4c0eef3_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24877_51b471aa08_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_12 = value_9.invoke(value_11)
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
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_13)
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777(state, local_t2p_l24880_bb5bf4e857_0, local_t2p_l24881_7ee672f43d_1, local_t2p_l24882_405c369ab2_2, local_t2p_l24883_73abd30893_3, local_t2p_l24884_5fcd6dc8be_4):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777 = True
    with state._heap.frame(state, (local_t2p_l24880_bb5bf4e857_0, local_t2p_l24881_7ee672f43d_1, local_t2p_l24882_405c369ab2_2, local_t2p_l24883_73abd30893_3, local_t2p_l24884_5fcd6dc8be_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24882_405c369ab2_2.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l24880_bb5bf4e857_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[7].get() if value_11._addressed & (1 << 7) else value_11._fields[7])
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l24881_7ee672f43d_1.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_17 = value_14.invoke(value_16)
                    value_9 = value_17
                value_18 = _Cell(value_9)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e(state, local_t2p_l24885_8209b27260_0, local_t2p_l24886_35821d2c07_1, local_t2p_l24887_12f3177cdd_2):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e = True
    with state._heap.frame(state, (local_t2p_l24885_8209b27260_0, local_t2p_l24886_35821d2c07_1, local_t2p_l24887_12f3177cdd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24887_12f3177cdd_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_8)
                value_10 = not (value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("t2p: window open handler requires a callable")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_11)
                        _stmt_stack[-1].append(value_12)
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
                value_13 = None
                try:
                    value_15 = local_t2p_l24885_8209b27260_0.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l24887_12f3177cdd_2.get()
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
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                if value_13 is not None:
                    raise value_13
                value_14._cell(7).value = _storage._store_722c8d56560652(value_14._cell(7).value, value_23)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa(state, local_t2p_l24888_525bedd9de_0, local_t2p_l24889_4a068e9581_1, local_t2p_l24890_69e200711d_2, local_t2p_l24891_104fede90d_3):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa = True
    with state._heap.frame(state, (local_t2p_l24888_525bedd9de_0, local_t2p_l24889_4a068e9581_1, local_t2p_l24890_69e200711d_2, local_t2p_l24891_104fede90d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24891_104fede90d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("webContents event")
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09(state, value_9, value_10)
                value_12 = value_11 != "will-navigate"
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l24891_104fede90d_3.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(1.0)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_18)
                    value_20 = not (value_19)
                    value_13 = value_20
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("t2p: WebContents event selection needs admission")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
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
                value_23 = local_t2p_l24889_4a068e9581_1.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[6].get() if value_24._addressed & (1 << 6) else value_24._fields[6])
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l24891_104fede90d_3.get()
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = 1.0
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
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = value_26.capacity
                try:
                    value_26.cells.append(_Cell(value_32))
                    value_34 = len(value_26.cells)
                    value_26.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                    if value_26.capacity != value_33:
                        value_26.owner = object()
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
            try:
                value_35 = local_t2p_l24888_525bedd9de_0.get()
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _roots.operands[0].append(value_36)
                return value_36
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

def fn_t2p_rt_electron_main_ts_t2p_static_fn_12_f0b2815a60(state, local_t2p_l24892_9c41558720_0):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_12_f0b2815a60"
    with state._heap.frame(state, (local_t2p_l24892_9c41558720_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24892_9c41558720_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.invoke()
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

def fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620(state, local_t2p_l24893_9bcf683120_0, local_t2p_l24894_d6ede6fdc5_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620"
    with state._heap.frame(state, (local_t2p_l24893_9bcf683120_0, local_t2p_l24894_d6ede6fdc5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24893_9bcf683120_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24894_d6ede6fdc5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba(state, value_4, value_6)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7(state, local_t2p_l24895_7c2283f126_0, local_t2p_l24896_f5f725d0d3_1, local_t2p_l24897_48abab72d1_2):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7 = True
    with state._heap.frame(state, (local_t2p_l24895_7c2283f126_0, local_t2p_l24896_f5f725d0d3_1, local_t2p_l24897_48abab72d1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24895_7c2283f126_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_7)
                _stmt_stack[-1].append(value_8)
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3(state, local_t2p_l24898_f639a9ddb7_0, local_t2p_l24899_bba6d2730a_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3 = True
    with state._heap.frame(state, (local_t2p_l24898_f639a9ddb7_0, local_t2p_l24899_bba6d2730a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: BrowserWindow requires construction")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa(state, local_t2p_l24900_1b69b1f771_0, local_t2p_l24901_ad81c202cb_1, local_t2p_l24902_39dd744fa4_2):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa = True
    with state._heap.frame(state, (local_t2p_l24900_1b69b1f771_0, local_t2p_l24901_ad81c202cb_1, local_t2p_l24902_39dd744fa4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24900_1b69b1f771_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24902_39dd744fa4_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l24901_ad81c202cb_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17(state, value_5, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735(state, local_t2p_l24903_45f068559d_0):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735 = True
    with state._heap.frame(state, (local_t2p_l24903_45f068559d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24903_45f068559d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3)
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
                value_5 = local_t2p_l24903_45f068559d_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_6)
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
                value_8 = local_t2p_l24903_45f068559d_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9)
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80(state, local_t2p_l24904_b2df0f0c75_0):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80 = True
    with state._heap.frame(state, (local_t2p_l24904_b2df0f0c75_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l24904_b2df0f0c75_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                local_t2p_l24905_1a8554d46d_4 = value_4
                _roots.scopes[-1].append(local_t2p_l24905_1a8554d46d_4)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l24904_b2df0f0c75_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l24906_44d39c4815_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l24906_44d39c4815_11)
                    value_14 = value_13
                if value_6 is not None:
                    raise value_6
                value_7._cell(5).value = value_14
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
                    local_t2p_l24907_2b4b4e3134_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l24907_2b4b4e3134_14
                            value_17 = local_t2p_l24905_1a8554d46d_4
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_16 < value_21
                            value_23 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_23:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l24905_1a8554d46d_4
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l24907_2b4b4e3134_14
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
                                value_29 = value_25.cells[value_28].get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _storage._copy_722c8d56560652(value_29, False)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l24904_b2df0f0c75_0.get()
                                _stmt_stack[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                _stmt_stack[-1].append(value_34)
                                value_35 = _storage._copy_722c8d56560652(value_34, False)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                with _roots.heap.scope_context:
                                    try:
                                        value_37 = _Vector([], 0)
                                        local_t2p_l24908_d648a872b6_37 = _roots.bind(_Cell(value_37))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_39 = _roots.keep(local_t2p_l24908_d648a872b6_37)
                                    value_40 = value_39
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_31, value_36, value_41)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_43 = local_t2p_l24907_2b4b4e3134_14
                                value_44 = value_43 + 1.0
                                local_t2p_l24907_2b4b4e3134_14 = value_44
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
                value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_45)
                _roots.operands[0].append(value_45)
                return value_45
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

def fn_t2p_rt_electron_main_ts_active_3755___in_fb9dd6067a(state):
    "Generated function: fn_t2p_rt_electron_main_ts_active_3755___in_fb9dd6067a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71922_5b8c78b210_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71922_5b8c78b210_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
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

def fn_t2p_rt_electron_main_ts_t2p_u7432705f727_9ed0c03577(state):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_u7432705f727_9ed0c03577"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_main_ts_active_3755___in_fb9dd6067a(state)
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
