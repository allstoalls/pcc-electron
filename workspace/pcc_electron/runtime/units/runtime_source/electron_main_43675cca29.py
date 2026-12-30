# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
def fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1):
    "Generated function: fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba"
    global _linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba, unit_9cf40e83cb9a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_main_ts_jsWithElectronMa_527879ddba = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1_135d58562b_0.get()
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
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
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
                value_11 = local_t2p_l1_135d58562b_0.get()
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
                            value_16 = local_t2p_l1_135d58562b_0.get()
                            _stmt_stack[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l1_135d58562b_0.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l2_2f5406a576_1.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            def value_24(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8(state, capture0, capture1)
                                def clone():
                                    value_25 = capture0.get()
                                    value_26 = _Cell(value_25)
                                    value_27 = capture1.get()
                                    value_28 = value_27.clone() if value_27 is not None else None
                                    value_29 = _Cell(value_28)
                                    return value_24(value_26, value_29)
                                return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8), (state, capture0, capture1,))
                            value_30 = _roots.keep(value_24(value_21, value_23))
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsWithIsolatedGlobal_1_7be883eb74(state, value_19, value_31)
                            _stmt_stack[-1].append(value_32)
                            raise _Return(value_32)
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_33 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
                                _stmt_stack[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = len(value_34.cells)
                                value_36 = int(value_35) & ((1 << 64) - 1)
                                value_37 = value_36 > 0
                                if value_37:
                                    _stmt_stack.append([])
                                    try:
                                        value_38 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = state.global_t2p_rt_electron_main_ts_active_3755____aa5e8e6e12.get()
                                        _stmt_stack[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = len(value_40.cells)
                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                        value_43 = value_42 - 1
                                        value_44 = int(value_43) & ((1 << 64) - 1)
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_38.get()
                                        _stmt_stack[-1].append(value_45)
                                        if value_44 < 0 or value_44 > len(value_45.cells):
                                            raise PortableFault(1, None)
                                        for value_46 in value_45.cells[value_44:]:
                                            value_46.clear()
                                        del value_45.cells[value_44:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                _roots.operands[0].append(value_20)
                return value_20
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
def fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364(state, local_t2p_l3_4724bf89c3_0):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364 = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0,)) as _roots:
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
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_8)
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
                local_t2p_l4_683efe3e44_20 = value_20
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l3_4724bf89c3_0.get()
                value_23 = value_22 == "app"
                if value_23:
                    try:
                        value_24 = local_t2p_l4_683efe3e44_20
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                        _roots.operands[0].append(value_26)
                        return value_26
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
                value_27 = local_t2p_l3_4724bf89c3_0.get()
                value_28 = value_27 == "BrowserWindow"
                if value_28:
                    try:
                        value_29 = local_t2p_l4_683efe3e44_20
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
                        _roots.operands[0].append(value_31)
                        return value_31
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
                value_32 = local_t2p_l3_4724bf89c3_0.get()
                value_33 = value_32 == "ipcMain"
                if value_33:
                    try:
                        value_34 = local_t2p_l4_683efe3e44_20
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        value_36 = (value_35._fields[6].get() if value_35._addressed & (1 << 6) else value_35._fields[6])
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                        _roots.operands[0].append(value_38)
                        return value_38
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
                value_39 = local_t2p_l3_4724bf89c3_0.get()
                value_40 = value_39 == "nativeTheme"
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l4_683efe3e44_20
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = (value_42._fields[7].get() if value_42._addressed & (1 << 7) else value_42._fields[7])
                        _stmt_stack[-1].append(value_43)
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                        value_46 = value_45 != "darwin"
                        if value_46:
                            _stmt_stack.append([])
                            try:
                                value_47 = _Cell("t2p: nativeTheme requires its selected platform profile")
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_47)
                                _stmt_stack[-1].append(value_48)
                                _roots.operands[0].append(value_48)
                                return value_48
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_49 = local_t2p_l4_683efe3e44_20
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        value_51 = (value_50._fields[20].get() if value_50._addressed & (1 << 20) else value_50._fields[20])
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                        _roots.operands[0].append(value_53)
                        return value_53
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
                value_54 = local_t2p_l3_4724bf89c3_0.get()
                value_55 = value_54 == "nativeImage"
                value_56 = value_55
                if not value_55:
                    value_57 = local_t2p_l3_4724bf89c3_0.get()
                    value_58 = value_57 == "Tray"
                    value_56 = value_58
                if value_56:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l4_683efe3e44_20
                        if value_59 is None:
                            raise PortableFault(1, None)
                        value_60 = value_59.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = (value_60._fields[7].get() if value_60._addressed & (1 << 7) else value_60._fields[7])
                        _stmt_stack[-1].append(value_61)
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                        value_64 = value_63 != "darwin"
                        if value_64:
                            _stmt_stack.append([])
                            try:
                                value_65 = _Cell("t2p: nativeImage/Tray need their selected Darwin profile")
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_65)
                                _stmt_stack[-1].append(value_66)
                                _roots.operands[0].append(value_66)
                                return value_66
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_67 = local_t2p_l3_4724bf89c3_0.get()
                        value_68 = value_67 == "Tray"
                        if value_68:
                            value_70 = local_t2p_l4_683efe3e44_20
                            if value_70 is None:
                                raise PortableFault(1, None)
                            value_71 = value_70.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = (value_71._fields[19].get() if value_71._addressed & (1 << 19) else value_71._fields[19])
                            _stmt_stack[-1].append(value_72)
                            if value_72 is None:
                                raise PortableFault(1, None)
                            value_73 = value_72.get()
                            _stmt_stack[-1].append(value_73)
                            value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                            _stmt_stack[-1].append(value_74)
                            value_69 = value_74
                        else:
                            value_75 = local_t2p_l4_683efe3e44_20
                            if value_75 is None:
                                raise PortableFault(1, None)
                            value_76 = value_75.get()
                            _stmt_stack[-1].append(value_76)
                            value_77 = (value_76._fields[18].get() if value_76._addressed & (1 << 18) else value_76._fields[18])
                            _stmt_stack[-1].append(value_77)
                            if value_77 is None:
                                raise PortableFault(1, None)
                            value_78 = value_77.get()
                            _stmt_stack[-1].append(value_78)
                            value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                            _stmt_stack[-1].append(value_79)
                            value_69 = value_79
                        _roots.operands[0].append(value_69)
                        return value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l3_4724bf89c3_0.get()
                value_81 = value_80 == "powerMonitor"
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l4_683efe3e44_20
                        if value_82 is None:
                            raise PortableFault(1, None)
                        value_83 = value_82.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = (value_83._fields[7].get() if value_83._addressed & (1 << 7) else value_83._fields[7])
                        _stmt_stack[-1].append(value_84)
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = (value_85._fields[1].get() if value_85._addressed & (1 << 1) else value_85._fields[1])
                        value_87 = value_86 != "darwin"
                        if value_87:
                            _stmt_stack.append([])
                            try:
                                value_88 = _Cell("t2p: Electron powerMonitor needs its selected Darwin profile")
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_88)
                                _stmt_stack[-1].append(value_89)
                                _roots.operands[0].append(value_89)
                                return value_89
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_90 = local_t2p_l4_683efe3e44_20
                        if value_90 is None:
                            raise PortableFault(1, None)
                        value_91 = value_90.get()
                        value_92 = (value_91._fields[17].get() if value_91._addressed & (1 << 17) else value_91._fields[17])
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92.get()
                        value_94 = (value_93._fields[0].get() if value_93._addressed & (1 << 0) else value_93._fields[0])
                        _roots.operands[0].append(value_94)
                        return value_94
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
                value_95 = local_t2p_l3_4724bf89c3_0.get()
                value_96 = value_95 == "session"
                value_97 = value_96
                if not value_96:
                    value_98 = local_t2p_l3_4724bf89c3_0.get()
                    value_99 = value_98 == "systemPreferences"
                    value_97 = value_99
                if value_97:
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l4_683efe3e44_20
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = (value_101._fields[7].get() if value_101._addressed & (1 << 7) else value_101._fields[7])
                        _stmt_stack[-1].append(value_102)
                        if value_102 is None:
                            raise PortableFault(1, None)
                        value_103 = value_102.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = (value_103._fields[1].get() if value_103._addressed & (1 << 1) else value_103._fields[1])
                        value_105 = value_104 != "darwin"
                        if value_105:
                            _stmt_stack.append([])
                            try:
                                value_106 = _Cell("t2p: Electron session bindings require their selected Darwin profile")
                                _stmt_stack[-1].append(value_106)
                                value_107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_106)
                                _stmt_stack[-1].append(value_107)
                                _roots.operands[0].append(value_107)
                                return value_107
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_108 = local_t2p_l3_4724bf89c3_0.get()
                        value_109 = value_108 == "session"
                        if value_109:
                            value_111 = local_t2p_l4_683efe3e44_20
                            if value_111 is None:
                                raise PortableFault(1, None)
                            value_112 = value_111.get()
                            _stmt_stack[-1].append(value_112)
                            value_113 = (value_112._fields[12].get() if value_112._addressed & (1 << 12) else value_112._fields[12])
                            _stmt_stack[-1].append(value_113)
                            if value_113 is None:
                                raise PortableFault(1, None)
                            value_114 = value_113.get()
                            _stmt_stack[-1].append(value_114)
                            value_115 = (value_114._fields[0].get() if value_114._addressed & (1 << 0) else value_114._fields[0])
                            _stmt_stack[-1].append(value_115)
                            value_110 = value_115
                        else:
                            value_116 = local_t2p_l4_683efe3e44_20
                            if value_116 is None:
                                raise PortableFault(1, None)
                            value_117 = value_116.get()
                            _stmt_stack[-1].append(value_117)
                            value_118 = (value_117._fields[13].get() if value_117._addressed & (1 << 13) else value_117._fields[13])
                            _stmt_stack[-1].append(value_118)
                            if value_118 is None:
                                raise PortableFault(1, None)
                            value_119 = value_118.get()
                            _stmt_stack[-1].append(value_119)
                            value_120 = (value_119._fields[0].get() if value_119._addressed & (1 << 0) else value_119._fields[0])
                            _stmt_stack[-1].append(value_120)
                            value_110 = value_120
                        _roots.operands[0].append(value_110)
                        return value_110
                    except (_Return, _Thrown) as _stmt_error:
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
                value_121 = local_t2p_l3_4724bf89c3_0.get()
                value_122 = value_121 == "randomUUID"
                if value_122:
                    try:
                        value_123 = local_t2p_l4_683efe3e44_20
                        if value_123 is None:
                            raise PortableFault(1, None)
                        value_124 = value_123.get()
                        value_125 = (value_124._fields[15].get() if value_124._addressed & (1 << 15) else value_124._fields[15])
                        _roots.operands[0].append(value_125)
                        return value_125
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
                value_126 = local_t2p_l3_4724bf89c3_0.get()
                value_127 = value_126 == "shell"
                if value_127:
                    _stmt_stack.append([])
                    try:
                        value_128 = local_t2p_l4_683efe3e44_20
                        if value_128 is None:
                            raise PortableFault(1, None)
                        value_129 = value_128.get()
                        _stmt_stack[-1].append(value_129)
                        value_130 = (value_129._fields[7].get() if value_129._addressed & (1 << 7) else value_129._fields[7])
                        _stmt_stack[-1].append(value_130)
                        if value_130 is None:
                            raise PortableFault(1, None)
                        value_131 = value_130.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = (value_131._fields[1].get() if value_131._addressed & (1 << 1) else value_131._fields[1])
                        value_133 = value_132 != "darwin"
                        if value_133:
                            _stmt_stack.append([])
                            try:
                                value_134 = _Cell("t2p: Electron shell requires its selected Darwin profile")
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_134)
                                _stmt_stack[-1].append(value_135)
                                _roots.operands[0].append(value_135)
                                return value_135
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_136 = local_t2p_l4_683efe3e44_20
                        if value_136 is None:
                            raise PortableFault(1, None)
                        value_137 = value_136.get()
                        value_138 = (value_137._fields[14].get() if value_137._addressed & (1 << 14) else value_137._fields[14])
                        if value_138 is None:
                            raise PortableFault(1, None)
                        value_139 = value_138.get()
                        value_140 = (value_139._fields[0].get() if value_139._addressed & (1 << 0) else value_139._fields[0])
                        _roots.operands[0].append(value_140)
                        return value_140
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
                value_141 = local_t2p_l3_4724bf89c3_0.get()
                value_142 = value_141 == "protocol"
                if value_142:
                    _stmt_stack.append([])
                    try:
                        value_143 = local_t2p_l4_683efe3e44_20
                        if value_143 is None:
                            raise PortableFault(1, None)
                        value_144 = value_143.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = (value_144._fields[7].get() if value_144._addressed & (1 << 7) else value_144._fields[7])
                        _stmt_stack[-1].append(value_145)
                        if value_145 is None:
                            raise PortableFault(1, None)
                        value_146 = value_145.get()
                        _stmt_stack[-1].append(value_146)
                        value_147 = (value_146._fields[1].get() if value_146._addressed & (1 << 1) else value_146._fields[1])
                        value_148 = value_147 != "darwin"
                        if value_148:
                            _stmt_stack.append([])
                            try:
                                value_149 = _Cell("t2p: Electron protocol requires its selected platform profile")
                                _stmt_stack[-1].append(value_149)
                                value_150 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_149)
                                _stmt_stack[-1].append(value_150)
                                _roots.operands[0].append(value_150)
                                return value_150
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_151 = local_t2p_l4_683efe3e44_20
                        if value_151 is None:
                            raise PortableFault(1, None)
                        value_152 = value_151.get()
                        value_153 = (value_152._fields[11].get() if value_152._addressed & (1 << 11) else value_152._fields[11])
                        if value_153 is None:
                            raise PortableFault(1, None)
                        value_154 = value_153.get()
                        value_155 = (value_154._fields[0].get() if value_154._addressed & (1 << 0) else value_154._fields[0])
                        _roots.operands[0].append(value_155)
                        return value_155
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
                value_156 = local_t2p_l3_4724bf89c3_0.get()
                value_157 = value_156 == "dialog"
                if value_157:
                    try:
                        value_158 = local_t2p_l4_683efe3e44_20
                        if value_158 is None:
                            raise PortableFault(1, None)
                        value_159 = value_158.get()
                        value_160 = (value_159._fields[10].get() if value_159._addressed & (1 << 10) else value_159._fields[10])
                        if value_160 is None:
                            raise PortableFault(1, None)
                        value_161 = value_160.get()
                        value_162 = (value_161._fields[0].get() if value_161._addressed & (1 << 0) else value_161._fields[0])
                        _roots.operands[0].append(value_162)
                        return value_162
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
                value_163 = local_t2p_l3_4724bf89c3_0.get()
                value_164 = value_163 == "Menu"
                value_165 = value_164
                if not value_164:
                    value_166 = local_t2p_l3_4724bf89c3_0.get()
                    value_167 = value_166 == "MenuItem"
                    value_165 = value_167
                if value_165:
                    _stmt_stack.append([])
                    try:
                        value_168 = local_t2p_l4_683efe3e44_20
                        if value_168 is None:
                            raise PortableFault(1, None)
                        value_169 = value_168.get()
                        _stmt_stack[-1].append(value_169)
                        value_170 = (value_169._fields[7].get() if value_169._addressed & (1 << 7) else value_169._fields[7])
                        _stmt_stack[-1].append(value_170)
                        if value_170 is None:
                            raise PortableFault(1, None)
                        value_171 = value_170.get()
                        _stmt_stack[-1].append(value_171)
                        value_172 = (value_171._fields[1].get() if value_171._addressed & (1 << 1) else value_171._fields[1])
                        value_173 = value_172 != "darwin"
                        if value_173:
                            _stmt_stack.append([])
                            try:
                                value_174 = _Cell("t2p: Electron Menu needs its selected Darwin profile")
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_174)
                                _stmt_stack[-1].append(value_175)
                                _roots.operands[0].append(value_175)
                                return value_175
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_176 = local_t2p_l3_4724bf89c3_0.get()
                        value_177 = value_176 == "Menu"
                        if value_177:
                            value_179 = local_t2p_l4_683efe3e44_20
                            if value_179 is None:
                                raise PortableFault(1, None)
                            value_180 = value_179.get()
                            _stmt_stack[-1].append(value_180)
                            value_181 = (value_180._fields[16].get() if value_180._addressed & (1 << 16) else value_180._fields[16])
                            _stmt_stack[-1].append(value_181)
                            if value_181 is None:
                                raise PortableFault(1, None)
                            value_182 = value_181.get()
                            _stmt_stack[-1].append(value_182)
                            value_183 = (value_182._fields[1].get() if value_182._addressed & (1 << 1) else value_182._fields[1])
                            _stmt_stack[-1].append(value_183)
                            value_178 = value_183
                        else:
                            value_184 = local_t2p_l4_683efe3e44_20
                            if value_184 is None:
                                raise PortableFault(1, None)
                            value_185 = value_184.get()
                            _stmt_stack[-1].append(value_185)
                            value_186 = (value_185._fields[16].get() if value_185._addressed & (1 << 16) else value_185._fields[16])
                            _stmt_stack[-1].append(value_186)
                            if value_186 is None:
                                raise PortableFault(1, None)
                            value_187 = value_186.get()
                            _stmt_stack[-1].append(value_187)
                            value_188 = (value_187._fields[2].get() if value_187._addressed & (1 << 2) else value_187._fields[2])
                            _stmt_stack[-1].append(value_188)
                            value_178 = value_188
                        _roots.operands[0].append(value_178)
                        return value_178
                    except (_Return, _Thrown) as _stmt_error:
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
                value_189 = local_t2p_l3_4724bf89c3_0.get()
                value_190 = value_189 == "clipboard"
                if value_190:
                    _stmt_stack.append([])
                    try:
                        value_191 = local_t2p_l4_683efe3e44_20
                        if value_191 is None:
                            raise PortableFault(1, None)
                        value_192 = value_191.get()
                        _stmt_stack[-1].append(value_192)
                        value_193 = (value_192._fields[7].get() if value_192._addressed & (1 << 7) else value_192._fields[7])
                        _stmt_stack[-1].append(value_193)
                        if value_193 is None:
                            raise PortableFault(1, None)
                        value_194 = value_193.get()
                        _stmt_stack[-1].append(value_194)
                        value_195 = (value_194._fields[1].get() if value_194._addressed & (1 << 1) else value_194._fields[1])
                        value_196 = value_195 != "darwin"
                        if value_196:
                            _stmt_stack.append([])
                            try:
                                value_197 = _Cell("t2p: Electron clipboard needs its selected platform profile")
                                _stmt_stack[-1].append(value_197)
                                value_198 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_197)
                                _stmt_stack[-1].append(value_198)
                                _roots.operands[0].append(value_198)
                                return value_198
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_199 = local_t2p_l4_683efe3e44_20
                        if value_199 is None:
                            raise PortableFault(1, None)
                        value_200 = value_199.get()
                        value_201 = (value_200._fields[9].get() if value_200._addressed & (1 << 9) else value_200._fields[9])
                        if value_201 is None:
                            raise PortableFault(1, None)
                        value_202 = value_201.get()
                        value_203 = (value_202._fields[0].get() if value_202._addressed & (1 << 0) else value_202._fields[0])
                        _roots.operands[0].append(value_203)
                        return value_203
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
                value_204 = local_t2p_l3_4724bf89c3_0.get()
                value_205 = value_204 == "process"
                if value_205:
                    try:
                        value_206 = local_t2p_l4_683efe3e44_20
                        if value_206 is None:
                            raise PortableFault(1, None)
                        value_207 = value_206.get()
                        value_208 = (value_207._fields[3].get() if value_207._addressed & (1 << 3) else value_207._fields[3])
                        _roots.operands[0].append(value_208)
                        return value_208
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
                value_209 = local_t2p_l3_4724bf89c3_0.get()
                value_210 = value_209 == "resolve"
                if value_210:
                    try:
                        value_211 = local_t2p_l4_683efe3e44_20
                        if value_211 is None:
                            raise PortableFault(1, None)
                        value_212 = value_211.get()
                        value_213 = (value_212._fields[4].get() if value_212._addressed & (1 << 4) else value_212._fields[4])
                        if value_213 is None:
                            raise PortableFault(1, None)
                        value_214 = value_213.get()
                        value_215 = (value_214._fields[1].get() if value_214._addressed & (1 << 1) else value_214._fields[1])
                        _roots.operands[0].append(value_215)
                        return value_215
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
                value_216 = local_t2p_l3_4724bf89c3_0.get()
                value_217 = value_216 == "extname"
                if value_217:
                    try:
                        value_218 = local_t2p_l4_683efe3e44_20
                        if value_218 is None:
                            raise PortableFault(1, None)
                        value_219 = value_218.get()
                        value_220 = (value_219._fields[4].get() if value_219._addressed & (1 << 4) else value_219._fields[4])
                        if value_220 is None:
                            raise PortableFault(1, None)
                        value_221 = value_220.get()
                        value_222 = (value_221._fields[2].get() if value_221._addressed & (1 << 2) else value_221._fields[2])
                        _roots.operands[0].append(value_222)
                        return value_222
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
                value_223 = local_t2p_l3_4724bf89c3_0.get()
                value_224 = value_223 == "sep"
                if value_224:
                    try:
                        value_225 = local_t2p_l4_683efe3e44_20
                        if value_225 is None:
                            raise PortableFault(1, None)
                        value_226 = value_225.get()
                        value_227 = (value_226._fields[4].get() if value_226._addressed & (1 << 4) else value_226._fields[4])
                        if value_227 is None:
                            raise PortableFault(1, None)
                        value_228 = value_227.get()
                        value_229 = (value_228._fields[3].get() if value_228._addressed & (1 << 3) else value_228._fields[3])
                        _roots.operands[0].append(value_229)
                        return value_229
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
                value_230 = local_t2p_l3_4724bf89c3_0.get()
                value_231 = value_230 == "fileURLToPath"
                if value_231:
                    try:
                        value_232 = local_t2p_l4_683efe3e44_20
                        if value_232 is None:
                            raise PortableFault(1, None)
                        value_233 = value_232.get()
                        value_234 = (value_233._fields[4].get() if value_233._addressed & (1 << 4) else value_233._fields[4])
                        if value_234 is None:
                            raise PortableFault(1, None)
                        value_235 = value_234.get()
                        value_236 = (value_235._fields[4].get() if value_235._addressed & (1 << 4) else value_235._fields[4])
                        _roots.operands[0].append(value_236)
                        return value_236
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
                value_237 = local_t2p_l3_4724bf89c3_0.get()
                value_238 = "t2p: main native binding is not admitted: " + value_237
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_239)
                _stmt_stack[-1].append(value_240)
                _roots.operands[0].append(value_240)
                return value_240
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1) -> str:
    "Generated function: fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09"
    global _linked_fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09 = True
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 4
                if value_5:
                    try:
                        value_6 = local_t2p_l5_b0cb50bf84_0.get()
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
                value_8 = local_t2p_l6_67104717c4_1.get()
                value_9 = "t2p: native main " + value_8
                value_10 = value_9 + " requires its original string protocol"
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_11)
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
def fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2):
    "Generated function: fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17"
    global _linked_fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17, unit_232313f05355, unit_583df7cec974, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c790a5ee1f15, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17 = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7_cf2c831fd4_0.get()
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
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_8)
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
                value_10 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[22].get() if value_11._addressed & (1 << 22) else value_11._fields[22])
                _stmt_stack[-1].append(value_12)
                value_13 = value_12.tag
                value_14 = value_13 == 1
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l7_cf2c831fd4_0.get()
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
                        local_t2p_l10_bfb1783f2d_23 = value_23
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = local_t2p_l7_cf2c831fd4_0.get()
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
                                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_29)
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
                        value_31 = local_t2p_l10_bfb1783f2d_23
                        value_32 = not (value_31)
                        if value_32:
                            _stmt_stack.append([])
                            try:
                                value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell("Cannot create BrowserWindow before app is ready")
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_34, value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_37)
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
                value_39 = local_t2p_l7_cf2c831fd4_0.get()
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
                value_44 = local_t2p_l8_73d7c64049_1.get()
                _stmt_stack[-1].append(value_44)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_45 = value_43.invoke(value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l11_3de17e38ad_45 = value_45
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_47)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                value_49 = (value_48._fields[23].get() if value_48._addressed & (1 << 23) else value_48._fields[23])
                value_50 = not (value_49)
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l7_cf2c831fd4_0.get()
                        _stmt_stack[-1].append(value_51)
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = (value_52._fields[7].get() if value_52._addressed & (1 << 7) else value_52._fields[7])
                        _stmt_stack[-1].append(value_53)
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[6].get() if value_54._addressed & (1 << 6) else value_54._fields[6])
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l11_3de17e38ad_45
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_57 = value_55.invoke(value_56)
                        value_58 = not (value_57)
                        if value_58:
                            _stmt_stack.append([])
                            try:
                                value_59 = local_t2p_l7_cf2c831fd4_0.get()
                                _stmt_stack[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = (value_60._fields[7].get() if value_60._addressed & (1 << 7) else value_60._fields[7])
                                _stmt_stack[-1].append(value_61)
                                if value_61 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_61.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = (value_62._fields[5].get() if value_62._addressed & (1 << 5) else value_62._fields[5])
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l11_3de17e38ad_45
                                if value_63 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_63.invoke(value_64)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_66 = _Cell("t2p: Electron main retired during window creation")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_66)
                        _stmt_stack[-1].append(value_67)
                        _roots.operands[0].append(value_67)
                        return value_67
                    except (_Return, _Thrown) as _stmt_error:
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
                value_68 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[22].get() if value_69._addressed & (1 << 22) else value_69._fields[22])
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l9_48b1474cb7_2.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_24bb544553(state, value_71, value_73)
                _stmt_stack[-1].append(value_74)
                local_t2p_l12_ce5cecb714_74 = value_74
                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_74)
            except (_Return, _Thrown) as _stmt_error:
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
                value_76 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("WebContents")
                _stmt_stack[-1].append(value_80)
                with _roots.heap.scope_context:
                    try:
                        value_81 = [_Cell(item) for item in ("mainFrame", "setWindowOpenHandler", "on", "send",)]
                        value_82 = _Vector(value_81, 4)
                        local_t2p_l13_7c5e0b83ce_82 = _roots.bind(_Cell(value_82))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l13_7c5e0b83ce_82)
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(False)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsHostObject_21574____bfc507b52f(state, value_79, value_80, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                local_t2p_l14_1e0578a88a_88 = value_88
                _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_88)
            except (_Return, _Thrown) as _stmt_error:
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
                value_90 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("WebFrameMain")
                _stmt_stack[-1].append(value_94)
                with _roots.heap.scope_context:
                    try:
                        value_95 = _Vector([], 0)
                        local_t2p_l15_c11a0aeb31_95 = _roots.bind(_Cell(value_95))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = _roots.keep(local_t2p_l15_c11a0aeb31_95)
                    value_98 = value_97
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(False)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsHostObject_21574____bfc507b52f(state, value_93, value_94, value_99, value_100)
                _stmt_stack[-1].append(value_101)
                local_t2p_l16_0ee134e0ea_101 = value_101
                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_101)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_103 = local_t2p_l12_ce5cecb714_74
                        value_104 = local_t2p_l11_3de17e38ad_45
                        value_105 = local_t2p_l14_1e0578a88a_88
                        value_106 = local_t2p_l16_0ee134e0ea_101
                        with _roots.heap.scope_context:
                            try:
                                value_107 = _Vector([], 0)
                                local_t2p_l17_abcbcd630c_107 = _roots.bind(_Cell(value_107))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_109 = _roots.keep(local_t2p_l17_abcbcd630c_107)
                            value_110 = value_109
                        with _roots.heap.scope_context:
                            try:
                                value_111 = _Vector([], 0)
                                local_t2p_l18_8601e4b9fd_111 = _roots.bind(_Cell(value_111))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_113 = _roots.keep(local_t2p_l18_8601e4b9fd_111)
                            value_114 = value_113
                        value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = _Vector([], 0)
                                local_t2p_l19_4c1a73dcb3_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l19_4c1a73dcb3_116)
                            value_119 = value_118
                        value_120 = _roots.keep(Type_t2p_rt_electron_main_ts_JsMainWindow_302_7ca6150840(value_103, value_104, value_105, value_106, False, value_110, value_114, value_115, value_119))
                        local_t2p_l20_414de710bd_120 = _roots.bind(_Cell(value_120))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = _roots.keep(local_t2p_l20_414de710bd_120)
                    value_123 = value_122
                local_t2p_l21_5df930dc86_123 = value_123
                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_123)
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_125)
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125.get()
                _stmt_stack[-1].append(value_126)
                value_127 = (value_126._fields[8].get() if value_126._addressed & (1 << 8) else value_126._fields[8])
                _stmt_stack[-1].append(value_127)
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127.get()
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l21_5df930dc86_123
                value_130 = value_128.capacity
                try:
                    value_128.cells.append(_Cell(value_129))
                    value_131 = len(value_128.cells)
                    value_128.capacity = value_130 if value_131 <= value_130 else max(value_131, max(1, value_130 * 2))
                    if value_128.capacity != value_130:
                        value_128.owner = object()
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
                value_132 = local_t2p_l12_ce5cecb714_74
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("webContents")
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l14_1e0578a88a_88
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_133, value_134, value_136)
            except (_Return, _Thrown) as _stmt_error:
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
                value_138 = local_t2p_l14_1e0578a88a_88
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell("mainFrame")
                _stmt_stack[-1].append(value_140)
                value_141 = local_t2p_l16_0ee134e0ea_101
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_139, value_140, value_142)
            except (_Return, _Thrown) as _stmt_error:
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
                value_144 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_144)
                if value_144 is None:
                    raise PortableFault(1, None)
                value_145 = value_144.get()
                _stmt_stack[-1].append(value_145)
                value_146 = (value_145._fields[22].get() if value_145._addressed & (1 << 22) else value_145._fields[22])
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = local_t2p_l12_ce5cecb714_74
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = local_t2p_l11_3de17e38ad_45
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = local_t2p_l11_3de17e38ad_45
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = local_t2p_l21_5df930dc86_123
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                def value_158(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8(state, capture0, capture1, capture2)
                    def clone():
                        value_159 = capture0.get()
                        value_160 = _Cell(value_159)
                        value_161 = capture1.get()
                        value_162 = _storage._copy_e18b50ad06c684(value_161, True)
                        value_163 = _Cell(value_162)
                        value_164 = capture2.get()
                        value_165 = _Cell(value_164)
                        return value_158(value_160, value_163, value_165)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8), (state, capture0, capture1, capture2,))
                value_166 = _roots.keep(value_158(value_153, value_155, value_157))
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_17bb124003(state, value_147, value_149, value_151, value_167)
            except (_Return, _Thrown) as _stmt_error:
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
                value_169 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_169)
                if value_169 is None:
                    raise PortableFault(1, None)
                value_170 = value_169.get()
                _stmt_stack[-1].append(value_170)
                value_171 = (value_170._fields[22].get() if value_170._addressed & (1 << 22) else value_170._fields[22])
                _stmt_stack[-1].append(value_171)
                value_172 = value_171.tag
                value_173 = value_172 == 0
                if value_173:
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l12_ce5cecb714_74
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell("once")
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell("once")
                        _stmt_stack[-1].append(value_177)
                        value_178 = local_t2p_l12_ce5cecb714_74
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = local_t2p_l21_5df930dc86_123
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        def value_182(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_183 = capture0.get()
                                value_184 = _storage._copy_e18b50ad06c684(value_183, True)
                                value_185 = _Cell(value_184)
                                value_186 = capture1.get()
                                value_187 = _Cell(value_186)
                                return value_182(value_185, value_187)
                            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27), (state, capture0, capture1,))
                        value_188 = _roots.keep(value_182(value_179, value_181))
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_177, value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_175, value_176, value_191)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_193 = local_t2p_l12_ce5cecb714_74
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell("loadFile")
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell("loadFile")
                _stmt_stack[-1].append(value_196)
                value_197 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = local_t2p_l11_3de17e38ad_45
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = local_t2p_l12_ce5cecb714_74
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                def value_203(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_204 = capture0.get()
                        value_205 = _Cell(value_204)
                        value_206 = capture1.get()
                        value_207 = _storage._copy_e18b50ad06c684(value_206, True)
                        value_208 = _Cell(value_207)
                        value_209 = capture2.get()
                        value_210 = _storage._copy_e18b50ad06c684(value_209, True)
                        value_211 = _Cell(value_210)
                        return value_203(value_205, value_208, value_211)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17), (state, capture0, capture1, capture2,))
                value_212 = _roots.keep(value_203(value_198, value_200, value_202))
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_196, value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_194, value_195, value_215)
            except (_Return, _Thrown) as _stmt_error:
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
                value_217 = local_t2p_l12_ce5cecb714_74
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell("show")
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell("show")
                _stmt_stack[-1].append(value_220)
                value_221 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = local_t2p_l11_3de17e38ad_45
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                def value_225(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_226 = capture0.get()
                        value_227 = _Cell(value_226)
                        value_228 = capture1.get()
                        value_229 = _storage._copy_e18b50ad06c684(value_228, True)
                        value_230 = _Cell(value_229)
                        return value_225(value_227, value_230)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5), (state, capture0, capture1,))
                value_231 = _roots.keep(value_225(value_222, value_224))
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_220, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_218, value_219, value_234)
            except (_Return, _Thrown) as _stmt_error:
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
                value_236 = local_t2p_l12_ce5cecb714_74
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell("destroy")
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell("destroy")
                _stmt_stack[-1].append(value_239)
                value_240 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = local_t2p_l11_3de17e38ad_45
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                def value_244(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_245 = capture0.get()
                        value_246 = _Cell(value_245)
                        value_247 = capture1.get()
                        value_248 = _storage._copy_e18b50ad06c684(value_247, True)
                        value_249 = _Cell(value_248)
                        return value_244(value_246, value_249)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5), (state, capture0, capture1,))
                value_250 = _roots.keep(value_244(value_241, value_243))
                value_251 = _Cell(value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_239, value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_237, value_238, value_253)
            except (_Return, _Thrown) as _stmt_error:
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
                value_255 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_255)
                if value_255 is None:
                    raise PortableFault(1, None)
                value_256 = value_255.get()
                _stmt_stack[-1].append(value_256)
                value_257 = (value_256._fields[22].get() if value_256._addressed & (1 << 22) else value_256._fields[22])
                _stmt_stack[-1].append(value_257)
                value_258 = value_257.tag
                value_259 = value_258 == 0
                if value_259:
                    _stmt_stack.append([])
                    try:
                        value_260 = local_t2p_l12_ce5cecb714_74
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell("isDestroyed")
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell("isDestroyed")
                        _stmt_stack[-1].append(value_263)
                        value_264 = local_t2p_l7_cf2c831fd4_0.get()
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = local_t2p_l11_3de17e38ad_45
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = local_t2p_l21_5df930dc86_123
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        def value_270(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_271 = capture0.get()
                                value_272 = _Cell(value_271)
                                value_273 = capture1.get()
                                value_274 = _storage._copy_e18b50ad06c684(value_273, True)
                                value_275 = _Cell(value_274)
                                value_276 = capture2.get()
                                value_277 = _Cell(value_276)
                                return value_270(value_272, value_275, value_277)
                            return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777), (state, capture0, capture1, capture2,))
                        value_278 = _roots.keep(value_270(value_265, value_267, value_269))
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_263, value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_261, value_262, value_281)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_283 = local_t2p_l14_1e0578a88a_88
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell("setWindowOpenHandler")
                _stmt_stack[-1].append(value_285)
                value_286 = _Cell("setWindowOpenHandler")
                _stmt_stack[-1].append(value_286)
                value_287 = local_t2p_l21_5df930dc86_123
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                def value_289(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_290 = capture0.get()
                        value_291 = _Cell(value_290)
                        return value_289(value_291)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e), (state, capture0,))
                value_292 = _roots.keep(value_289(value_288))
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_286, value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_284, value_285, value_295)
            except (_Return, _Thrown) as _stmt_error:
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
                value_297 = local_t2p_l14_1e0578a88a_88
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = _Cell("on")
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell("on")
                _stmt_stack[-1].append(value_300)
                value_301 = local_t2p_l14_1e0578a88a_88
                value_302 = _Cell(value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = local_t2p_l21_5df930dc86_123
                value_304 = _Cell(value_303)
                _stmt_stack[-1].append(value_304)
                def value_305(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_306 = capture0.get()
                        value_307 = _storage._copy_e18b50ad06c684(value_306, True)
                        value_308 = _Cell(value_307)
                        value_309 = capture1.get()
                        value_310 = _Cell(value_309)
                        return value_305(value_308, value_310)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa), (state, capture0, capture1,))
                value_311 = _roots.keep(value_305(value_302, value_304))
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_300, value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell(value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_298, value_299, value_314)
            except (_Return, _Thrown) as _stmt_error:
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
                value_316 = local_t2p_l12_ce5cecb714_74
                _roots.operands[0].append(value_316)
                return value_316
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
def fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444(state, local_t2p_l22_ac72df1520_0):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444, unit_583df7cec974, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444 = True
    with state._heap.frame(state, (local_t2p_l22_ac72df1520_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l22_ac72df1520_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
def fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c, unit_583df7cec974, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_b0a5453c6c = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24_80c640f929_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_5)
                value_7 = not (value_6)
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l25_e68f9c066f_2.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_10)
                    value_12 = not (value_11)
                    value_8 = value_12
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: Electron main timers require a callable scheduler and cancellation pair")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_13)
                        _stmt_stack[-1].append(value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l23_70c7383ef8_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l24_80c640f929_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l25_e68f9c066f_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_583df7cec974.Type_t2p_rt_electron_window_transitions_ts_Js_246302e526._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8(state, value_16, value_18, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, local_t2p_l28_fa5f01525c_2, local_t2p_l29_4c5d1997b2_3):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b, unit_583df7cec974, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainWi_729f74006b = True
    with state._heap.frame(state, (local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, local_t2p_l28_fa5f01525c_2, local_t2p_l29_4c5d1997b2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l26_3953cfda15_0.get()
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
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_9)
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
                value_11 = local_t2p_l27_bbe1d21ecf_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_12)
                value_14 = not (value_13)
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l28_fa5f01525c_2.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_17)
                    value_19 = not (value_18)
                    value_15 = value_19
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell("t2p: Electron window timers require callable schedule and cancel")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_20)
                        _stmt_stack[-1].append(value_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l26_3953cfda15_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l27_bbe1d21ecf_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l28_fa5f01525c_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l29_4c5d1997b2_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = value_28
                _stmt_stack[-1].append(value_29)
                value_30 = unit_583df7cec974.Type_t2p_rt_electron_window_transitions_ts_Js_246302e526(1, (value_29,))
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8(state, value_23, value_25, value_27, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2(state, local_t2p_l30_f4b3324412_0):
    "Generated function: fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2"
    global _linked_fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2, unit_2c6c4e2fd794, unit_51fda80c043a, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2:
        from pcc_electron.runtime.units.runtime_source import electron_main_process_14eaa25968 as unit_2c6c4e2fd794
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2 = True
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l30_f4b3324412_0.get()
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
                value_9 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("Electron main process")
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Cell("platform")
                        value_15 = _Vector([value_14], 1)
                        local_t2p_l31_c45a39a612_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l31_c45a39a612_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsHostObject_21574____bfc507b52f(state, value_12, value_13, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l32_adacdc6612_21 = value_21
                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l32_adacdc6612_21
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("platform")
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l30_f4b3324412_0.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_24, value_25, value_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l32_adacdc6612_21
                _roots.operands[0].append(value_33)
                return value_33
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
def fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3):
    "Generated function: fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8"
    global _linked_fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8, unit_0b3ca18efdac, unit_3d3b7cf4586c, unit_3eb77e304436, unit_4af26af0e95d, unit_583df7cec974, unit_59bd8e19b0fc, unit_59e5b5f655e4, unit_6cd19567df97, unit_6ec0dbd18efc, unit_7687066f878b, unit_76da72ea933b, unit_7b3fe7ddb961, unit_7b538c3c2577, unit_8214ab73f18b, unit_8a4da01f0481, unit_978244ecfe9e, unit_99ce90b43d1a, unit_a2eb108baab0, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_ade2c7ca0b21, unit_c2ac3f5fb2c9, unit_c790a5ee1f15, unit_cda52676dcd1, unit_d31aac0c3202, unit_eb829ee37b31, unit_f0718a1c1525, unit_f352d4d30781, unit_f3e69b8f1871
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source import electron_main_paths_8d0ca94ca6 as unit_ade2c7ca0b21
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        from pcc_node_runtime.runtime.units.runtime_source import node_web_crypto_59afb58d5e as unit_cda52676dcd1
        from pcc_electron.runtime.units.runtime_source import electron_protocol_3bee5fda53 as unit_d31aac0c3202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_node_runtime.runtime.units.runtime_source import electron_node_uuid_c5f313b1c0 as unit_f0718a1c1525
        from pcc_electron.runtime.units.runtime_source import electron_main_metadata_5cbf3b28a1 as unit_f352d4d30781
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_mainEnvironment__61a44732e8 = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = value_7 != "darwin"
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l33_2273933e52_0.get()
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
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_14)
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
                        local_t2p_l37_91a9f6584d_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l37_91a9f6584d_17)
                    value_20 = value_19
                local_t2p_l38_1ba6fabe56_20 = value_20
                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_20)
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l39_f5e4bdac94_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l39_f5e4bdac94_23)
                    value_26 = value_25
                local_t2p_l40_8779ef86a9_26 = value_26
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l38_1ba6fabe56_20
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = len(value_29.cells)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = float(value_31)
                local_t2p_l41_2e65edf862_32 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l42_cf6373f4d7_33 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_35 = local_t2p_l42_cf6373f4d7_33
                            value_36 = local_t2p_l40_8779ef86a9_26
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
                                value_43 = local_t2p_l38_1ba6fabe56_20
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l40_8779ef86a9_26
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l42_cf6373f4d7_33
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
                                value_53 = local_t2p_l42_cf6373f4d7_33
                                value_54 = value_53 + 1.0
                                local_t2p_l42_cf6373f4d7_33 = value_54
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
                value_55 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = value_55.tag
                value_57 = value_56 != 0
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l38_1ba6fabe56_20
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
                        value_62 = local_t2p_l38_1ba6fabe56_20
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
                value_66 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("Electron main global")
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l38_1ba6fabe56_20
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(False)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsHostObject_21574____bfc507b52f(state, value_69, value_70, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                local_t2p_l43_afdf41e8b9_74 = value_74
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_74)
            except (_Return, _Thrown) as _stmt_error:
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
                value_76 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("Electron app")
                _stmt_stack[-1].append(value_80)
                with _roots.heap.scope_context:
                    try:
                        value_81 = _Cell("getAppPath")
                        value_82 = _Vector([value_81], 1)
                        local_t2p_l44_98e87f3811_82 = _roots.bind(_Cell(value_82))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l44_98e87f3811_82)
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(False)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsHostObject_21574____bfc507b52f(state, value_79, value_80, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                local_t2p_l45_43479e4ff3_88 = value_88
                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_88)
            except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = fn_t2p_rt_electron_main_ts_ownerProcess_108_ad2c2b5fe2(state, value_91)
                _stmt_stack[-1].append(value_92)
                local_t2p_l46_1d7e83e9bb_92 = value_92
                _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_92)
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l47_e24738c294_96 = _roots.bind(_Cell(value_96))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_98 = _roots.keep(local_t2p_l47_e24738c294_96)
                    value_99 = value_98
                local_t2p_l48_6e13c3f6c3_99 = value_99
                _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_99)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l49_dfa465f779_101 = value_101
                _roots.scopes[-1].append(local_t2p_l49_dfa465f779_101)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l50_a93244f920_103 = value_103
                _roots.scopes[-1].append(local_t2p_l50_a93244f920_103)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l51_495981ac44_105 = value_105
                _roots.scopes[-1].append(local_t2p_l51_495981ac44_105)
            except (_Return, _Thrown) as _stmt_error:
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
                value_107 = local_t2p_l43_afdf41e8b9_74
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87(state, value_108)
                _stmt_stack[-1].append(value_109)
                local_t2p_l52_4223434bf1_109 = value_109
                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_109)
            except (_Return, _Thrown) as _stmt_error:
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
                value_111 = local_t2p_l50_a93244f920_103
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _stmt_stack[-1].append(value_112)
                value_113 = (value_112._fields[1].get() if value_112._addressed & (1 << 1) else value_112._fields[1])
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675(state, value_114)
                _stmt_stack[-1].append(value_115)
                local_t2p_l53_5fc9cb59f5_115 = value_115
                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_115)
            except (_Return, _Thrown) as _stmt_error:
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
                value_117 = local_t2p_l48_6e13c3f6c3_99
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l43_afdf41e8b9_74
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_d31aac0c3202.fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b(state, value_118, value_120)
                _stmt_stack[-1].append(value_121)
                local_t2p_l54_0591951947_121 = value_121
                _roots.scopes[-1].append(local_t2p_l54_0591951947_121)
            except (_Return, _Thrown) as _stmt_error:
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
                value_123 = local_t2p_l48_6e13c3f6c3_99
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = local_t2p_l54_0591951947_121
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = local_t2p_l50_a93244f920_103
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127.get()
                _stmt_stack[-1].append(value_128)
                value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_3d3b7cf4586c.fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731(state, value_124, value_126, value_130, value_134)
                _stmt_stack[-1].append(value_135)
                local_t2p_l55_88de113ff7_135 = value_135
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_135)
            except (_Return, _Thrown) as _stmt_error:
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
                value_137 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l48_6e13c3f6c3_99
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = local_t2p_l50_a93244f920_103
                if value_141 is None:
                    raise PortableFault(1, None)
                value_142 = value_141.get()
                _stmt_stack[-1].append(value_142)
                value_143 = (value_142._fields[0].get() if value_142._addressed & (1 << 0) else value_142._fields[0])
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l51_495981ac44_105
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_a09be47576(state, value_138, value_140, value_144, value_146)
                _stmt_stack[-1].append(value_147)
                local_t2p_l56_3eec12e389_147 = value_147
                _roots.scopes[-1].append(local_t2p_l56_3eec12e389_147)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_149 = local_t2p_l43_afdf41e8b9_74
                        value_150 = local_t2p_l45_43479e4ff3_88
                        value_151 = local_t2p_l56_3eec12e389_147
                        value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_152)
                        value_153 = local_t2p_l46_1d7e83e9bb_92
                        value_154 = local_t2p_l49_dfa465f779_101
                        value_155 = local_t2p_l48_6e13c3f6c3_99
                        value_156 = local_t2p_l48_6e13c3f6c3_99
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c(state, value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = local_t2p_l33_2273933e52_0.get()
                        _stmt_stack[-1].append(value_159)
                        with _roots.heap.scope_context:
                            try:
                                value_160 = _Vector([], 0)
                                local_t2p_l57_b6d032597d_160 = _roots.bind(_Cell(value_160))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_162 = _roots.keep(local_t2p_l57_b6d032597d_160)
                            value_163 = value_162
                        value_164 = unit_99ce90b43d1a.fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b(state)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_7b538c3c2577.fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc(state)
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l54_0591951947_121
                        value_167 = local_t2p_l55_88de113ff7_135
                        value_168 = local_t2p_l50_a93244f920_103
                        if value_168 is None:
                            raise PortableFault(1, None)
                        value_169 = value_168.get()
                        _stmt_stack[-1].append(value_169)
                        value_170 = (value_169._fields[1].get() if value_169._addressed & (1 << 1) else value_169._fields[1])
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_3eb77e304436.fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2(state, value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_4af26af0e95d.fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff(state)
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_f0718a1c1525.fn_t2p_rt_electron_node_uuid_ts_jsElectronN_41b35d76d1(state)
                        _stmt_stack[-1].append(value_174)
                        value_175 = local_t2p_l53_5fc9cb59f5_115
                        value_176 = local_t2p_l48_6e13c3f6c3_99
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = local_t2p_l50_a93244f920_103
                        if value_178 is None:
                            raise PortableFault(1, None)
                        value_179 = value_178.get()
                        _stmt_stack[-1].append(value_179)
                        value_180 = (value_179._fields[0].get() if value_179._addressed & (1 << 0) else value_179._fields[0])
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_6cd19567df97.fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc(state, value_177, value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = local_t2p_l52_4223434bf1_109
                        value_184 = local_t2p_l52_4223434bf1_109
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = local_t2p_l53_5fc9cb59f5_115
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = local_t2p_l50_a93244f920_103
                        if value_188 is None:
                            raise PortableFault(1, None)
                        value_189 = value_188.get()
                        _stmt_stack[-1].append(value_189)
                        value_190 = (value_189._fields[1].get() if value_189._addressed & (1 << 1) else value_189._fields[1])
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = local_t2p_l48_6e13c3f6c3_99
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_a2eb108baab0.fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c(state, value_185, value_187, value_191, value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = local_t2p_l51_495981ac44_105
                        value_196 = local_t2p_l50_a93244f920_103
                        if value_196 is None:
                            raise PortableFault(1, None)
                        value_197 = value_196.get()
                        _stmt_stack[-1].append(value_197)
                        value_198 = (value_197._fields[1].get() if value_197._addressed & (1 << 1) else value_197._fields[1])
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = local_t2p_l51_495981ac44_105
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = local_t2p_l48_6e13c3f6c3_99
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = local_t2p_l43_afdf41e8b9_74
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = unit_0b3ca18efdac.fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c(state, value_199, value_201, value_203, value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = _roots.keep(Type_t2p_rt_electron_main_ts_JsElectronMain_3_376399bd52(value_149, value_150, value_152, value_153, value_154, value_155, value_158, value_159, value_163, value_164, value_165, value_166, value_167, value_172, value_173, value_174, value_175, value_182, value_183, value_194, value_206, value_195, value_151, True))
                        local_t2p_l58_6c79e4146d_207 = _roots.bind(_Cell(value_207))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_209 = _roots.keep(local_t2p_l58_6c79e4146d_207)
                    value_210 = value_209
                local_t2p_l59_1390630493_210 = value_210
                _roots.scopes[-1].append(local_t2p_l59_1390630493_210)
            except (_Return, _Thrown) as _stmt_error:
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
                value_212 = None
                try:
                    value_214 = local_t2p_l48_6e13c3f6c3_99
                    if value_214 is None:
                        raise PortableFault(1, None)
                    value_215 = value_214.get()
                    _stmt_stack[-1].append(value_215)
                    value_213 = value_215
                except PortableFault as value_216:
                    value_212 = value_216
                    value_213 = None
                value_217 = local_t2p_l59_1390630493_210
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                def value_219(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620(state, capture0, _Cell(argument1))
                    def clone():
                        value_220 = capture0.get()
                        value_221 = _Cell(value_220)
                        return value_219(value_221)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620), (state, capture0,))
                value_222 = _roots.keep(value_219(value_218))
                if value_212 is not None:
                    raise value_212
                value_213._cell(0).value = value_222
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l60_9f8a8b22eb_222 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_224 = local_t2p_l60_9f8a8b22eb_222
                            value_225 = local_t2p_l41_2e65edf862_32
                            value_226 = value_224 < value_225
                            value_227 = value_226
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_227:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_228 = local_t2p_l43_afdf41e8b9_74
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = local_t2p_l38_1ba6fabe56_20
                                if value_230 is None:
                                    raise PortableFault(1, None)
                                value_231 = value_230.get()
                                _stmt_stack[-1].append(value_231)
                                value_232 = local_t2p_l60_9f8a8b22eb_222
                                value_233 = value_232
                                if math.isnan(value_233):
                                    value_233 = 0
                                elif math.isinf(value_233):
                                    value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
                                else:
                                    value_233 = int(value_233)
                                value_234 = int(value_233) & ((1 << 64) - 1)
                                if value_234 < 0 or value_234 >= len(value_231.cells):
                                    raise PortableFault(1, None)
                                value_235 = value_231.cells[value_234].get()
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                value_237 = local_t2p_l38_1ba6fabe56_20
                                if value_237 is None:
                                    raise PortableFault(1, None)
                                value_238 = value_237.get()
                                _stmt_stack[-1].append(value_238)
                                value_239 = local_t2p_l60_9f8a8b22eb_222
                                value_240 = value_239
                                if math.isnan(value_240):
                                    value_240 = 0
                                elif math.isinf(value_240):
                                    value_240 = ((1 << 64) - 1) if value_240 > 0 else 0
                                else:
                                    value_240 = int(value_240)
                                value_241 = int(value_240) & ((1 << 64) - 1)
                                if value_241 < 0 or value_241 >= len(value_238.cells):
                                    raise PortableFault(1, None)
                                value_242 = value_238.cells[value_241].get()
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, value_243)
                                _stmt_stack[-1].append(value_244)
                                value_245 = _Cell(value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_229, value_236, value_245)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_247 = local_t2p_l60_9f8a8b22eb_222
                                value_248 = value_247 + 1.0
                                local_t2p_l60_9f8a8b22eb_222 = value_248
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
                value_249 = local_t2p_l43_afdf41e8b9_74
                value_250 = value_249.tag
                value_251 = value_250 == 7
                if value_251:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l61_2f58a2b6a6_251 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_253 = local_t2p_l61_2f58a2b6a6_251
                                    value_254 = local_t2p_l40_8779ef86a9_26
                                    if value_254 is None:
                                        raise PortableFault(1, None)
                                    value_255 = value_254.get()
                                    value_256 = len(value_255.cells)
                                    value_257 = int(value_256) & ((1 << 64) - 1)
                                    value_258 = float(value_257)
                                    value_259 = value_253 < value_258
                                    value_260 = value_259
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_260:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_261 = local_t2p_l40_8779ef86a9_26
                                            if value_261 is None:
                                                raise PortableFault(1, None)
                                            value_262 = value_261.get()
                                            value_263 = local_t2p_l61_2f58a2b6a6_251
                                            value_264 = value_263
                                            if math.isnan(value_264):
                                                value_264 = 0
                                            elif math.isinf(value_264):
                                                value_264 = ((1 << 64) - 1) if value_264 > 0 else 0
                                            else:
                                                value_264 = int(value_264)
                                            value_265 = int(value_264) & ((1 << 64) - 1)
                                            if value_265 < 0 or value_265 >= len(value_262.cells):
                                                raise PortableFault(1, None)
                                            value_266 = value_262.cells[value_265].get()
                                            local_t2p_l62_b3013a9588_266 = value_266
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_268 = local_t2p_l62_b3013a9588_266
                                            value_269 = value_268 == "Response"
                                            if value_269:
                                                value_271 = local_t2p_l62_b3013a9588_266
                                                value_272 = _Cell(value_271)
                                                _stmt_stack[-1].append(value_272)
                                                value_273 = unit_59e5b5f655e4.fn_t2p_rt_node_fetch_ts_jsNodeFetchBinding__0234065633(state, value_272)
                                                _stmt_stack[-1].append(value_273)
                                                value_270 = value_273
                                            else:
                                                value_274 = local_t2p_l62_b3013a9588_266
                                                value_275 = value_274 == "Uint8Array"
                                                if value_275:
                                                    value_277 = unit_cda52676dcd1.fn_t2p_rt_node_web_crypto_ts_jsNodeUint8Arr_1a7deb9ec8(state)
                                                    _stmt_stack[-1].append(value_277)
                                                    value_276 = value_277
                                                else:
                                                    value_278 = local_t2p_l62_b3013a9588_266
                                                    value_279 = _Cell(value_278)
                                                    _stmt_stack[-1].append(value_279)
                                                    value_280 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, value_279)
                                                    _stmt_stack[-1].append(value_280)
                                                    value_276 = value_280
                                                value_270 = value_276
                                            local_t2p_l63_db453540ac_280 = value_270
                                            _roots.scopes[-1].append(local_t2p_l63_db453540ac_280)
                                        with _roots.heap.statement_context:
                                            value_282 = local_t2p_l43_afdf41e8b9_74
                                            if value_282.tag != 7:
                                                raise PortableFault(1, None)
                                            value_283 = value_282._read(0)
                                            _stmt_stack[-1].append(value_283)
                                            value_284 = _Cell(value_283)
                                            _stmt_stack[-1].append(value_284)
                                            value_285 = local_t2p_l62_b3013a9588_266
                                            value_286 = _Cell(value_285)
                                            _stmt_stack[-1].append(value_286)
                                            value_287 = local_t2p_l63_db453540ac_280
                                            value_288 = _Cell(value_287)
                                            _stmt_stack[-1].append(value_288)
                                            value_289 = _Cell(False)
                                            _stmt_stack[-1].append(value_289)
                                            value_290 = _Cell(True)
                                            _stmt_stack[-1].append(value_290)
                                            value_291 = _Cell(True)
                                            _stmt_stack[-1].append(value_291)
                                            value_292 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_284, value_286, value_288, value_289, value_290, value_291)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_293 = local_t2p_l61_2f58a2b6a6_251
                                        value_294 = value_293 + 1.0
                                        local_t2p_l61_2f58a2b6a6_251 = value_294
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
                value_295 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_295)
                value_296 = value_295.tag
                value_297 = value_296 != 0
                if value_297:
                    _stmt_stack.append([])
                    try:
                        value_298 = local_t2p_l43_afdf41e8b9_74
                        value_299 = _Cell(value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell("setTimeout")
                        _stmt_stack[-1].append(value_300)
                        value_301 = local_t2p_l34_ff37ecc8ca_1.get()
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell(value_301)
                        _stmt_stack[-1].append(value_302)
                        value_303 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_299, value_300, value_302)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_304 = local_t2p_l43_afdf41e8b9_74
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = _Cell("clearTimeout")
                        _stmt_stack[-1].append(value_306)
                        value_307 = local_t2p_l35_b2aa569bbd_2.get()
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_305, value_306, value_308)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_310 = local_t2p_l43_afdf41e8b9_74
                value_311 = _Cell(value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell("globalThis")
                _stmt_stack[-1].append(value_312)
                value_313 = local_t2p_l43_afdf41e8b9_74
                value_314 = _Cell(value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_311, value_312, value_314)
            except (_Return, _Thrown) as _stmt_error:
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
                value_316 = local_t2p_l43_afdf41e8b9_74
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell("process")
                _stmt_stack[-1].append(value_318)
                value_319 = local_t2p_l46_1d7e83e9bb_92
                value_320 = _Cell(value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_317, value_318, value_320)
            except (_Return, _Thrown) as _stmt_error:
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
                value_322 = local_t2p_l43_afdf41e8b9_74
                value_323 = _Cell(value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell("URL")
                _stmt_stack[-1].append(value_324)
                value_325 = local_t2p_l49_dfa465f779_101
                if value_325 is None:
                    raise PortableFault(1, None)
                value_326 = value_325.get()
                _stmt_stack[-1].append(value_326)
                value_327 = (value_326._fields[0].get() if value_326._addressed & (1 << 0) else value_326._fields[0])
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell(value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_323, value_324, value_328)
            except (_Return, _Thrown) as _stmt_error:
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
                value_330 = local_t2p_l43_afdf41e8b9_74
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell("NaN")
                _stmt_stack[-1].append(value_332)
                if 0.0 == 0.0:
                    value_333 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_333 = 0.0 / 0.0
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_334)
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_331, value_332, value_336)
            except (_Return, _Thrown) as _stmt_error:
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
                value_338 = local_t2p_l43_afdf41e8b9_74
                value_339 = _Cell(value_338)
                _stmt_stack[-1].append(value_339)
                value_340 = _Cell("Infinity")
                _stmt_stack[-1].append(value_340)
                if 0.0 == 0.0:
                    value_341 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_341 = 1.0 / 0.0
                value_342 = _Cell(value_341)
                _stmt_stack[-1].append(value_342)
                value_343 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_342)
                _stmt_stack[-1].append(value_343)
                value_344 = _Cell(value_343)
                _stmt_stack[-1].append(value_344)
                value_345 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_339, value_340, value_344)
            except (_Return, _Thrown) as _stmt_error:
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
                value_346 = local_t2p_l45_43479e4ff3_88
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = _Cell("getAppPath")
                _stmt_stack[-1].append(value_348)
                value_349 = _Cell("getAppPath")
                _stmt_stack[-1].append(value_349)
                value_350 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell(value_350)
                _stmt_stack[-1].append(value_351)
                def value_352(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_353 = capture0.get()
                        value_354 = _Cell(value_353)
                        return value_352(value_354)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7), (state, capture0,))
                value_355 = _roots.keep(value_352(value_351))
                value_356 = _Cell(value_355)
                _stmt_stack[-1].append(value_356)
                value_357 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_349, value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = _Cell(value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_347, value_348, value_358)
            except (_Return, _Thrown) as _stmt_error:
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
                value_360 = _Cell("BrowserWindow")
                _stmt_stack[-1].append(value_360)
                value_361 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, value_360)
                _stmt_stack[-1].append(value_361)
                local_t2p_l64_adcd6ff785_361 = value_361
                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_361)
            except (_Return, _Thrown) as _stmt_error:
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
                value_363 = local_t2p_l56_3eec12e389_147
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_7385fc6fec(state, value_364)
                _stmt_stack[-1].append(value_365)
                local_t2p_l65_f9c133897b_365 = value_365
                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_365)
            except (_Return, _Thrown) as _stmt_error:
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
                value_367 = local_t2p_l64_adcd6ff785_361
                if value_367 is None:
                    raise PortableFault(1, None)
                value_368 = value_367.get()
                _stmt_stack[-1].append(value_368)
                value_369 = (value_368._fields[0].get() if value_368._addressed & (1 << 0) else value_368._fields[0])
                value_370 = _Cell(value_369)
                _stmt_stack[-1].append(value_370)
                value_371 = local_t2p_l64_adcd6ff785_361
                if value_371 is None:
                    raise PortableFault(1, None)
                value_372 = value_371.get()
                _stmt_stack[-1].append(value_372)
                value_373 = (value_372._fields[1].get() if value_372._addressed & (1 << 1) else value_372._fields[1])
                value_374 = _Cell(value_373)
                _stmt_stack[-1].append(value_374)
                def value_375():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_375()
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3), (state, ))
                value_376 = _roots.keep(value_375())
                value_377 = _Cell(value_376)
                _stmt_stack[-1].append(value_377)
                value_378 = local_t2p_l59_1390630493_210
                value_379 = _Cell(value_378)
                _stmt_stack[-1].append(value_379)
                def value_380(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_381 = capture0.get()
                        value_382 = _Cell(value_381)
                        return value_380(value_382)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa), (state, capture0,))
                value_383 = _roots.keep(value_380(value_379))
                value_384 = _Cell(value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = local_t2p_l64_adcd6ff785_361
                if value_385 is None:
                    raise PortableFault(1, None)
                value_386 = value_385.get()
                _stmt_stack[-1].append(value_386)
                value_387 = (value_386._fields[2].get() if value_386._addressed & (1 << 2) else value_386._fields[2])
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSourceHostFunction_8437_76287ef64f(state, value_370, value_374, value_377, value_384, value_388)
                _stmt_stack[-1].append(value_389)
                local_t2p_l66_5e235f308e_389 = value_389
                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_389)
            except (_Return, _Thrown) as _stmt_error:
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
                value_391 = local_t2p_l66_5e235f308e_389
                value_392 = value_391.tag
                value_393 = value_392 == 7
                if value_393:
                    _stmt_stack.append([])
                    try:
                        value_394 = local_t2p_l66_5e235f308e_389
                        if value_394.tag != 7:
                            raise PortableFault(1, None)
                        value_395 = value_394._read(0)
                        _stmt_stack[-1].append(value_395)
                        value_396 = _Cell(value_395)
                        _stmt_stack[-1].append(value_396)
                        value_397 = _Cell("prototype")
                        _stmt_stack[-1].append(value_397)
                        value_398 = local_t2p_l65_f9c133897b_365
                        value_399 = _Cell(value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = _Cell(False)
                        _stmt_stack[-1].append(value_400)
                        value_401 = _Cell(False)
                        _stmt_stack[-1].append(value_401)
                        value_402 = _Cell(False)
                        _stmt_stack[-1].append(value_402)
                        value_403 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_396, value_397, value_399, value_400, value_401, value_402)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_404 = local_t2p_l65_f9c133897b_365
                value_405 = _Cell(value_404)
                _stmt_stack[-1].append(value_405)
                value_406 = _Cell("constructor")
                _stmt_stack[-1].append(value_406)
                value_407 = local_t2p_l66_5e235f308e_389
                value_408 = _Cell(value_407)
                _stmt_stack[-1].append(value_408)
                value_409 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_405, value_406, value_408)
            except (_Return, _Thrown) as _stmt_error:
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
                value_410 = None
                try:
                    value_412 = local_t2p_l59_1390630493_210
                    if value_412 is None:
                        raise PortableFault(1, None)
                    value_413 = value_412.get()
                    value_411 = value_413
                except PortableFault as value_414:
                    value_410 = value_414
                    value_411 = None
                value_415 = local_t2p_l66_5e235f308e_389
                if value_410 is not None:
                    raise value_410
                value_411._cell(2).value = value_415
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_416 = local_t2p_l59_1390630493_210
                _roots.operands[0].append(value_416)
                return value_416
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

def fn_t2p_rt_electron_main_ts_jsElectronMainSt_1b25fb540d(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1):
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainSt_1b25fb540d"
    with state._heap.frame(state, (local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l67_c324e1f797_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l68_7c1e8a52bd_1.get()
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

def fn_t2p_rt_electron_main_ts_jsElectronMainAt_cbc7641560(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainAt_cbc7641560"
    with state._heap.frame(state, (local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l70_df915044d4_1.get()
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
                value_8 = local_t2p_l71_410ee583b3_2.get()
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
def fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028, unit_c790a5ee1f15
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028:
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028 = True
    with state._heap.frame(state, (local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l72_8a8b358134_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l74_dfd2936577_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l75_8904cfc5f1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l73_0c46b7f83c_1.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l73_0c46b7f83c_1.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2(state, value_8, value_10, value_12, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9, unit_583df7cec974, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainCl_49c11079e9 = True
    with state._heap.frame(state, (local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l77_93acd82ba8_1.get()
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
                    value_8 = local_t2p_l77_93acd82ba8_1.get()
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
                value_11 = local_t2p_l76_7abea40ec6_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[22].get() if value_12._addressed & (1 << 22) else value_12._fields[22])
                _stmt_stack[-1].append(value_13)
                value_14 = value_13.tag
                value_15 = value_14 == 1
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l76_7abea40ec6_0.get()
                                    _stmt_stack[-1].append(value_18)
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = (value_19._fields[22].get() if value_19._addressed & (1 << 22) else value_19._fields[22])
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = local_t2p_l77_93acd82ba8_1.get()
                                    _stmt_stack[-1].append(value_22)
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell("closed")
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269(state, value_21, value_25, value_26)
                                except (_Return, _Thrown) as _stmt_error:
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
                                        value_28 = local_t2p_l76_7abea40ec6_0.get()
                                        _stmt_stack[-1].append(value_28)
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = (value_29._fields[22].get() if value_29._addressed & (1 << 22) else value_29._fields[22])
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = local_t2p_l77_93acd82ba8_1.get()
                                        _stmt_stack[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_e21e0aa7ae(state, value_31, value_35)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_37():
                                            try:
                                                local_t2p_l78_74f2c69a00_37 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_39 = local_t2p_l78_74f2c69a00_37
                                                        value_40 = local_t2p_l76_7abea40ec6_0.get()
                                                        if value_40 is None:
                                                            raise PortableFault(1, None)
                                                        value_41 = value_40.get()
                                                        value_42 = (value_41._fields[8].get() if value_41._addressed & (1 << 8) else value_41._fields[8])
                                                        if value_42 is None:
                                                            raise PortableFault(1, None)
                                                        value_43 = value_42.get()
                                                        value_44 = len(value_43.cells)
                                                        value_45 = int(value_44) & ((1 << 64) - 1)
                                                        value_46 = float(value_45)
                                                        value_47 = value_39 < value_46
                                                        value_48 = value_47
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_48:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_49 = local_t2p_l76_7abea40ec6_0.get()
                                                            _stmt_stack[-1].append(value_49)
                                                            if value_49 is None:
                                                                raise PortableFault(1, None)
                                                            value_50 = value_49.get()
                                                            _stmt_stack[-1].append(value_50)
                                                            value_51 = (value_50._fields[8].get() if value_50._addressed & (1 << 8) else value_50._fields[8])
                                                            _stmt_stack[-1].append(value_51)
                                                            if value_51 is None:
                                                                raise PortableFault(1, None)
                                                            value_52 = value_51.get()
                                                            _stmt_stack[-1].append(value_52)
                                                            value_53 = local_t2p_l78_74f2c69a00_37
                                                            value_54 = value_53
                                                            if math.isnan(value_54):
                                                                value_54 = 0
                                                            elif math.isinf(value_54):
                                                                value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                                            else:
                                                                value_54 = int(value_54)
                                                            value_55 = int(value_54) & ((1 << 64) - 1)
                                                            if value_55 < 0 or value_55 >= len(value_52.cells):
                                                                raise PortableFault(1, None)
                                                            value_56 = value_52.cells[value_55].get()
                                                            _stmt_stack[-1].append(value_56)
                                                            if value_56 is None:
                                                                raise PortableFault(1, None)
                                                            value_57 = value_56.get()
                                                            _stmt_stack[-1].append(value_57)
                                                            value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                                                            _stmt_stack[-1].append(value_58)
                                                            value_59 = _Cell(value_58)
                                                            _stmt_stack[-1].append(value_59)
                                                            value_60 = local_t2p_l77_93acd82ba8_1.get()
                                                            _stmt_stack[-1].append(value_60)
                                                            if value_60 is None:
                                                                raise PortableFault(1, None)
                                                            value_61 = value_60.get()
                                                            _stmt_stack[-1].append(value_61)
                                                            value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                                            _stmt_stack[-1].append(value_62)
                                                            value_63 = _Cell(value_62)
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_59, value_63)
                                                            if value_64:
                                                                with _roots.heap.statement_context:
                                                                    try:
                                                                        value_65 = local_t2p_l78_74f2c69a00_37
                                                                        local_t2p_l79_e582939d8a_65 = value_65
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_67 = local_t2p_l79_e582939d8a_65
                                                                                value_68 = value_67 + 1.0
                                                                                value_69 = local_t2p_l76_7abea40ec6_0.get()
                                                                                if value_69 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_70 = value_69.get()
                                                                                value_71 = (value_70._fields[8].get() if value_70._addressed & (1 << 8) else value_70._fields[8])
                                                                                if value_71 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_72 = value_71.get()
                                                                                value_73 = len(value_72.cells)
                                                                                value_74 = int(value_73) & ((1 << 64) - 1)
                                                                                value_75 = float(value_74)
                                                                                value_76 = value_68 < value_75
                                                                                value_77 = value_76
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            if not value_77:
                                                                                break
                                                                            try:
                                                                                try:
                                                                                    value_78 = None
                                                                                    try:
                                                                                        value_80 = local_t2p_l76_7abea40ec6_0.get()
                                                                                        if value_80 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_81 = value_80.get()
                                                                                        value_82 = (value_81._fields[8].get() if value_81._addressed & (1 << 8) else value_81._fields[8])
                                                                                        if value_82 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_83 = value_82.get()
                                                                                        value_79 = value_83
                                                                                    except PortableFault as value_84:
                                                                                        value_78 = value_84
                                                                                        value_79 = None
                                                                                    value_85 = local_t2p_l79_e582939d8a_65
                                                                                    value_86 = value_85
                                                                                    if math.isnan(value_86):
                                                                                        value_86 = 0
                                                                                    elif math.isinf(value_86):
                                                                                        value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                                                                                    else:
                                                                                        value_86 = int(value_86)
                                                                                    value_87 = int(value_86) & ((1 << 64) - 1)
                                                                                    value_88 = local_t2p_l76_7abea40ec6_0.get()
                                                                                    if value_88 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_89 = value_88.get()
                                                                                    value_90 = (value_89._fields[8].get() if value_89._addressed & (1 << 8) else value_89._fields[8])
                                                                                    if value_90 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_91 = value_90.get()
                                                                                    value_92 = local_t2p_l79_e582939d8a_65
                                                                                    value_93 = value_92 + 1.0
                                                                                    value_94 = value_93
                                                                                    if math.isnan(value_94):
                                                                                        value_94 = 0
                                                                                    elif math.isinf(value_94):
                                                                                        value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                                                                    else:
                                                                                        value_94 = int(value_94)
                                                                                    value_95 = int(value_94) & ((1 << 64) - 1)
                                                                                    if value_95 < 0 or value_95 >= len(value_91.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_96 = value_91.cells[value_95].get()
                                                                                    if value_78 is not None:
                                                                                        raise value_78
                                                                                    if value_87 < 0 or value_87 >= len(value_79.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_79.cells[value_87].value = value_96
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
                                                                                    value_97 = local_t2p_l79_e582939d8a_65
                                                                                    value_98 = value_97 + 1.0
                                                                                    local_t2p_l79_e582939d8a_65 = value_98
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
                                                                    value_99 = local_t2p_l76_7abea40ec6_0.get()
                                                                    _stmt_stack[-1].append(value_99)
                                                                    if value_99 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_100 = value_99.get()
                                                                    _stmt_stack[-1].append(value_100)
                                                                    value_101 = (value_100._fields[8].get() if value_100._addressed & (1 << 8) else value_100._fields[8])
                                                                    _stmt_stack[-1].append(value_101)
                                                                    if value_101 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_102 = value_101.get()
                                                                    _stmt_stack[-1].append(value_102)
                                                                    value_103 = len(value_102.cells)
                                                                    value_104 = int(value_103) & ((1 << 64) - 1)
                                                                    value_105 = value_104 > 0
                                                                    if value_105:
                                                                        with _roots.heap.statement_context:
                                                                            value_106 = local_t2p_l76_7abea40ec6_0.get()
                                                                            _stmt_stack[-1].append(value_106)
                                                                            if value_106 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_107 = value_106.get()
                                                                            _stmt_stack[-1].append(value_107)
                                                                            value_108 = (value_107._fields[8].get() if value_107._addressed & (1 << 8) else value_107._fields[8])
                                                                            _stmt_stack[-1].append(value_108)
                                                                            value_109 = local_t2p_l76_7abea40ec6_0.get()
                                                                            _stmt_stack[-1].append(value_109)
                                                                            if value_109 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_110 = value_109.get()
                                                                            _stmt_stack[-1].append(value_110)
                                                                            value_111 = (value_110._fields[8].get() if value_110._addressed & (1 << 8) else value_110._fields[8])
                                                                            _stmt_stack[-1].append(value_111)
                                                                            if value_111 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_112 = value_111.get()
                                                                            _stmt_stack[-1].append(value_112)
                                                                            value_113 = len(value_112.cells)
                                                                            value_114 = int(value_113) & ((1 << 64) - 1)
                                                                            value_115 = value_114 - 1
                                                                            value_116 = int(value_115) & ((1 << 64) - 1)
                                                                            if value_108 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_117 = value_108.get()
                                                                            _stmt_stack[-1].append(value_117)
                                                                            if value_116 < 0 or value_116 > len(value_117.cells):
                                                                                raise PortableFault(1, None)
                                                                            for value_118 in value_117.cells[value_116:]:
                                                                                value_118.clear()
                                                                            del value_117.cells[value_116:]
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
                                                            value_119 = local_t2p_l78_74f2c69a00_37
                                                            value_120 = value_119 + 1.0
                                                            local_t2p_l78_74f2c69a00_37 = value_120
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_37()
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
                value_121 = local_t2p_l76_7abea40ec6_0.get()
                _stmt_stack[-1].append(value_121)
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121.get()
                _stmt_stack[-1].append(value_122)
                value_123 = (value_122._fields[5].get() if value_122._addressed & (1 << 5) else value_122._fields[5])
                _stmt_stack[-1].append(value_123)
                if value_123 is None:
                    raise PortableFault(1, None)
                value_124 = value_123.get()
                _stmt_stack[-1].append(value_124)
                value_125 = (value_124._fields[0].get() if value_124._addressed & (1 << 0) else value_124._fields[0])
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l77_93acd82ba8_1.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                def value_128(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80(state, capture0)
                    def clone():
                        value_129 = capture0.get()
                        value_130 = _Cell(value_129)
                        return value_128(value_130)
                    return _Function(fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80), (state, capture0,))
                value_131 = _roots.keep(value_128(value_127))
                if value_125 is None:
                    raise PortableFault(1, None)
                value_132 = value_125.invoke(value_131)
                _stmt_stack[-1].append(value_132)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2) -> None:
    "Generated function: fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8"
    global _linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8, unit_583df7cec974
    if not _linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8:
        from pcc_electron.runtime.units.runtime_source import electron_window_transitions_be3f7e08c2 as unit_583df7cec974
        _linked_fn_t2p_rt_electron_main_ts_jsElectronMainFu_fe45046da8 = True
    with state._heap.frame(state, (local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l80_57d75c6e32_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[23].get() if value_5._addressed & (1 << 23) else value_5._fields[23])
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l81_ac80d6242e_1.get()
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
                        value_12 = local_t2p_l80_57d75c6e32_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[22].get() if value_13._addressed & (1 << 22) else value_13._fields[22])
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l81_ac80d6242e_1.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l82_620cd159b2_2.get()
                        if value_20:
                            value_21 = "enter-full-screen"
                        else:
                            value_21 = "leave-full-screen"
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_13f2e12269(state, value_15, value_19, value_22)
                    except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3(state, local_t2p_l83_8862fa430a_0) -> None:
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
    with state._heap.frame(state, (local_t2p_l83_8862fa430a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l83_8862fa430a_0.get()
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
                    value_8 = local_t2p_l83_8862fa430a_0.get()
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
                    value_13 = local_t2p_l83_8862fa430a_0.get()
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
                        local_t2p_l84_b80febd6a6_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l84_b80febd6a6_16)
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
                value_20 = local_t2p_l83_8862fa430a_0.get()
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
                local_t2p_l85_d19e62c43f_24 = value_24
                _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l83_8862fa430a_0.get()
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
                local_t2p_l86_e42fdd540d_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l83_8862fa430a_0.get()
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
                local_t2p_l87_b8501ed3b0_36 = _roots.bind(_Cell(value_36))
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l83_8862fa430a_0.get()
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
                local_t2p_l88_53a4f681e3_42 = _roots.bind(_Cell(value_42))
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l83_8862fa430a_0.get()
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
                local_t2p_l89_8ab40717a2_48 = _roots.bind(_Cell(value_48))
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l83_8862fa430a_0.get()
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
                local_t2p_l90_7eadb0def4_54 = _roots.bind(_Cell(value_54))
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l83_8862fa430a_0.get()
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
                local_t2p_l91_73f9084c56_60 = _roots.bind(_Cell(value_60))
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = local_t2p_l83_8862fa430a_0.get()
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
                local_t2p_l92_887e886a3b_66 = _roots.bind(_Cell(value_66))
            except (_Return, _Thrown) as _stmt_error:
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
                value_68 = local_t2p_l83_8862fa430a_0.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[22].get() if value_69._addressed & (1 << 22) else value_69._fields[22])
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_583df7cec974.fn_t2p_rt_electron_window_transitions_ts_js_ea18daa1e5(state, value_71)
                _stmt_stack[-1].append(value_72)
                local_t2p_l93_bae8f70828_72 = _roots.bind(_Cell(value_72))
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l83_8862fa430a_0.get()
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = (value_75._fields[6].get() if value_75._addressed & (1 << 6) else value_75._fields[6])
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMainRet_8e18163d79(state, value_77)
            except (_Return, _Thrown) as _stmt_error:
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
                value_79 = local_t2p_l83_8862fa430a_0.get()
                _stmt_stack[-1].append(value_79)
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _stmt_stack[-1].append(value_80)
                value_81 = (value_80._fields[9].get() if value_80._addressed & (1 << 9) else value_80._fields[9])
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_99ce90b43d1a.fn_t2p_rt_electron_clipboard_ts_jsElectronC_0dcbf53233(state, value_82)
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l83_8862fa430a_0.get()
                _stmt_stack[-1].append(value_84)
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84.get()
                _stmt_stack[-1].append(value_85)
                value_86 = (value_85._fields[10].get() if value_85._addressed & (1 << 10) else value_85._fields[10])
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_7b538c3c2577.fn_t2p_rt_electron_dialog_ts_jsElectronDial_2bb13bbb8b(state, value_87)
            except (_Return, _Thrown) as _stmt_error:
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
                value_89 = local_t2p_l83_8862fa430a_0.get()
                _stmt_stack[-1].append(value_89)
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89.get()
                _stmt_stack[-1].append(value_90)
                value_91 = (value_90._fields[16].get() if value_90._addressed & (1 << 16) else value_90._fields[16])
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_jsElectronMenuRe_f03f648c5b(state, value_92)
            except (_Return, _Thrown) as _stmt_error:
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
                value_94 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_96 = local_t2p_l85_d19e62c43f_24
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.invoke()
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_95:
                        raise
                except BaseException as value_95:
                    value_94 = value_95
                if not isinstance(value_94, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_94):
                            with _roots.heap.statement_context:
                                value_98 = None
                                try:
                                    try:
                                        def value_100():
                                            _stmt_stack.append([])
                                            try:
                                                value_101 = local_t2p_l86_e42fdd540d_30.get()
                                                _stmt_stack[-1].append(value_101)
                                                if value_101 is None:
                                                    raise PortableFault(1, None)
                                                value_102 = value_101.invoke()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_100()
                                    except _Thrown as value_99:
                                        raise
                                except BaseException as value_99:
                                    value_98 = value_99
                                if not isinstance(value_98, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_98):
                                            def value_103():
                                                with _roots.heap.statement_context:
                                                    value_104 = None
                                                    try:
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_106 = local_t2p_l87_b8501ed3b0_36.get()
                                                                _stmt_stack[-1].append(value_106)
                                                                if value_106 is None:
                                                                    raise PortableFault(1, None)
                                                                value_107 = value_106.invoke()
                                                        except _Thrown as value_105:
                                                            raise
                                                    except BaseException as value_105:
                                                        value_104 = value_105
                                                    if not isinstance(value_104, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_104):
                                                                with _roots.heap.statement_context:
                                                                    value_108 = None
                                                                    try:
                                                                        try:
                                                                            with _roots.heap.statement_context:
                                                                                value_110 = local_t2p_l88_53a4f681e3_42.get()
                                                                                _stmt_stack[-1].append(value_110)
                                                                                if value_110 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_111 = value_110.invoke()
                                                                        except _Thrown as value_109:
                                                                            raise
                                                                    except BaseException as value_109:
                                                                        value_108 = value_109
                                                                    if not isinstance(value_108, (_Exit, _Abort)):
                                                                        try:
                                                                            with _Unwinding(state, value_108):
                                                                                with _roots.heap.statement_context:
                                                                                    value_112 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_114():
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_115 = local_t2p_l89_8ab40717a2_48.get()
                                                                                                    _stmt_stack[-1].append(value_115)
                                                                                                    if value_115 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_116 = value_115.invoke()
                                                                                            value_114()
                                                                                        except _Thrown as value_113:
                                                                                            raise
                                                                                    except BaseException as value_113:
                                                                                        value_112 = value_113
                                                                                    if not isinstance(value_112, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_112):
                                                                                                def value_117():
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_118 = None
                                                                                                        try:
                                                                                                            try:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_120 = local_t2p_l90_7eadb0def4_54.get()
                                                                                                                    _stmt_stack[-1].append(value_120)
                                                                                                                    if value_120 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_121 = value_120.invoke()
                                                                                                            except _Thrown as value_119:
                                                                                                                raise
                                                                                                        except BaseException as value_119:
                                                                                                            value_118 = value_119
                                                                                                        if not isinstance(value_118, (_Exit, _Abort)):
                                                                                                            try:
                                                                                                                with _Unwinding(state, value_118):
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_122 = None
                                                                                                                        try:
                                                                                                                            try:
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_124 = local_t2p_l91_73f9084c56_60.get()
                                                                                                                                    _stmt_stack[-1].append(value_124)
                                                                                                                                    if value_124 is None:
                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                    value_125 = value_124.invoke()
                                                                                                                            except _Thrown as value_123:
                                                                                                                                raise
                                                                                                                        except BaseException as value_123:
                                                                                                                            value_122 = value_123
                                                                                                                        if not isinstance(value_122, (_Exit, _Abort)):
                                                                                                                            try:
                                                                                                                                with _Unwinding(state, value_122):
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_126 = None
                                                                                                                                        try:
                                                                                                                                            try:
                                                                                                                                                def value_128():
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        value_129 = local_t2p_l92_887e886a3b_66.get()
                                                                                                                                                        _stmt_stack[-1].append(value_129)
                                                                                                                                                        if value_129 is None:
                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                        value_130 = value_129.invoke()
                                                                                                                                                value_128()
                                                                                                                                            except _Thrown as value_127:
                                                                                                                                                raise
                                                                                                                                        except BaseException as value_127:
                                                                                                                                            value_126 = value_127
                                                                                                                                        if not isinstance(value_126, (_Exit, _Abort)):
                                                                                                                                            try:
                                                                                                                                                with _Unwinding(state, value_126):
                                                                                                                                                    def value_131():
                                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                                            value_132 = local_t2p_l93_bae8f70828_72.get()
                                                                                                                                                            _stmt_stack[-1].append(value_132)
                                                                                                                                                            if value_132 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_133 = value_132.invoke()
                                                                                                                                                    value_131()
                                                                                                                                            except BaseException as value_127:
                                                                                                                                                value_126 = value_127
                                                                                                                                        if value_126 is not None:
                                                                                                                                            raise value_126
                                                                                                                            except BaseException as value_123:
                                                                                                                                value_122 = value_123
                                                                                                                        if value_122 is not None:
                                                                                                                            raise value_122
                                                                                                            except BaseException as value_119:
                                                                                                                value_118 = value_119
                                                                                                        if value_118 is not None:
                                                                                                            raise value_118
                                                                                                value_117()
                                                                                        except BaseException as value_113:
                                                                                            value_112 = value_113
                                                                                    if value_112 is not None:
                                                                                        raise value_112
                                                                        except BaseException as value_109:
                                                                            value_108 = value_109
                                                                    if value_108 is not None:
                                                                        raise value_108
                                                        except BaseException as value_105:
                                                            value_104 = value_105
                                                    if value_104 is not None:
                                                        raise value_104
                                            value_103()
                                    except BaseException as value_99:
                                        value_98 = value_99
                                if value_98 is not None:
                                    raise value_98
                    except BaseException as value_95:
                        value_94 = value_95
                if value_94 is not None:
                    raise value_94
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ts_t2p_static_fn_40_330be6fe1a(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_40_330be6fe1a"
    with state._heap.frame(state, (local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l94_457d2acd90_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l95_83189293b8_1.get()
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
def fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8(state, local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_40_609c651fd8 = True
    with state._heap.frame(state, (local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l96_15cb31a92e_0.get()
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
                        local_t2p_l98_fb80d8a83a_9 = _roots.bind(_Cell(value_9))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l98_fb80d8a83a_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l99_92f082e013_14 = value_14
                _roots.scopes[-1].append(local_t2p_l99_92f082e013_14)
            except (_Return, _Thrown) as _stmt_error:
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
                            value_18 = local_t2p_l97_710aa6b62f_1.get()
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
                                value_20 = local_t2p_l99_92f082e013_14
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

def fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2) -> bool:
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_80_2ec8c91fc8"
    with state._heap.frame(state, (local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l102_cfdbf1cea5_2.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l100_b145b592de_0.get()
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
                    value_13 = local_t2p_l101_11840e347f_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_14 = value_12.invoke(value_13)
                    value_7 = value_14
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
def fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_81_6efceaef27 = True
    with state._heap.frame(state, (local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l105_94afa48e74_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l103_c6600a5705_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_6, value_8)
                value_10 = not (value_9)
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l106_ce297db04e_3.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(0.0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_13, value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell("event")
                    _stmt_stack[-1].append(value_17)
                    value_18 = fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09(state, value_16, value_17)
                    value_19 = value_18 != "closed"
                    value_11 = value_19
                value_20 = value_11
                if not value_11:
                    value_21 = local_t2p_l106_ce297db04e_3.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(1.0)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_25)
                    value_27 = not (value_26)
                    value_20 = value_27
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_28 = _Cell("t2p: BrowserWindow event selection needs its original protocol")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_28)
                        _stmt_stack[-1].append(value_29)
                        _roots.operands[0].append(value_29)
                        return value_29
                    except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l104_7e36effbcb_1.get()
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = (value_31._fields[5].get() if value_31._addressed & (1 << 5) else value_31._fields[5])
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l106_ce297db04e_3.get()
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = 1.0
                if math.isnan(value_36):
                    value_36 = 0
                elif math.isinf(value_36):
                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                else:
                    value_36 = int(value_36)
                value_37 = int(value_36) & ((1 << 64) - 1)
                if value_37 < 0 or value_37 >= len(value_35.cells):
                    raise PortableFault(1, None)
                value_38 = value_35.cells[value_37].get()
                _stmt_stack[-1].append(value_38)
                value_39 = value_33.capacity
                try:
                    value_33.cells.append(_Cell(value_38))
                    value_40 = len(value_33.cells)
                    value_33.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                    if value_33.capacity != value_39:
                        value_33.owner = object()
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
                value_41 = local_t2p_l103_c6600a5705_0.get()
                _roots.operands[0].append(value_41)
                return value_41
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
def fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17(state, local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3, local_t2p_l111_90fcc95819_4):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_84_551bef8d17 = True
    with state._heap.frame(state, (local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3, local_t2p_l111_90fcc95819_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l110_ea352cdc7a_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l109_9cb708f1bd_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_7, value_9)
                value_11 = not (value_10)
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l111_90fcc95819_4.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = len(value_14.cells)
                    value_16 = int(value_15) & ((1 << 64) - 1)
                    value_17 = float(value_16)
                    value_18 = value_17 != 1.0
                    value_12 = value_18
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("t2p: BrowserWindow.loadFile receiver/options need admission")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l107_4e12ac27c8_0.get()
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[7].get() if value_22._addressed & (1 << 7) else value_22._fields[7])
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l108_d9cd7b3475_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l111_90fcc95819_4.get()
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = 0.0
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
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("loadFile")
                _stmt_stack[-1].append(value_33)
                value_34 = fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09(state, value_32, value_33)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_35 = value_25.invoke(value_26, value_34)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_87_073e31f1f5 = True
    with state._heap.frame(state, (local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l112_d2555c70f0_0.get()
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
                value_10 = local_t2p_l113_2af19f2002_1.get()
                _stmt_stack[-1].append(value_10)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_11 = value_9.invoke(value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5(state, local_t2p_l116_1b5eaeac14_0, local_t2p_l117_eddef7ff3e_1, local_t2p_l118_0f6ac37989_2, local_t2p_l119_ee62bc8e3f_3):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_89_a037fdd1a5 = True
    with state._heap.frame(state, (local_t2p_l116_1b5eaeac14_0, local_t2p_l117_eddef7ff3e_1, local_t2p_l118_0f6ac37989_2, local_t2p_l119_ee62bc8e3f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l116_1b5eaeac14_0.get()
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
                value_10 = local_t2p_l117_eddef7ff3e_1.get()
                _stmt_stack[-1].append(value_10)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_11 = value_9.invoke(value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, local_t2p_l124_90f030d837_4):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_90_f3b01bd777 = True
    with state._heap.frame(state, (local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, local_t2p_l124_90f030d837_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l122_6062ad4e09_2.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l120_83e9545801_0.get()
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
                    value_15 = local_t2p_l121_e79894b9e9_1.get()
                    _stmt_stack[-1].append(value_15)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_16 = value_14.invoke(value_15)
                    value_9 = value_16
                value_17 = _Cell(value_9)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_92_85ab67fd0e = True
    with state._heap.frame(state, (local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l127_ca7e0756c7_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_8)
                value_10 = not (value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("t2p: window open handler requires a callable")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_11)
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
                    value_15 = local_t2p_l125_dfc203f750_0.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l127_ca7e0756c7_2.get()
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
                if value_13 is not None:
                    raise value_13
                value_14._cell(7).value = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa(state, local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_94_2fd7758caa = True
    with state._heap.frame(state, (local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l131_8161343142_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("webContents event")
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_electron_main_ts_text_6690____0ebb300f09(state, value_9, value_10)
                value_12 = value_11 != "will-navigate"
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l131_8161343142_3.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(1.0)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_18)
                    value_20 = not (value_19)
                    value_13 = value_20
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("t2p: WebContents event selection needs admission")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_21)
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
                value_23 = local_t2p_l129_56603719a4_1.get()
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
                value_27 = local_t2p_l131_8161343142_3.get()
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
                value_32 = value_26.capacity
                try:
                    value_26.cells.append(_Cell(value_31))
                    value_33 = len(value_26.cells)
                    value_26.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                    if value_26.capacity != value_32:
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
                value_34 = local_t2p_l128_3a025aedb1_0.get()
                _roots.operands[0].append(value_34)
                return value_34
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

def fn_t2p_rt_electron_main_ts_t2p_static_fn_12_f0b2815a60(state, local_t2p_l132_5f21fb8a24_0):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_12_f0b2815a60"
    with state._heap.frame(state, (local_t2p_l132_5f21fb8a24_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l132_5f21fb8a24_0.get()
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

def fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620(state, local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_13_2ec9389620"
    with state._heap.frame(state, (local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l133_93c8fd8dd5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l134_a802cd0be7_1.get()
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
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7(state, local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_3ec50ce3a7 = True
    with state._heap.frame(state, (local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l135_096085a258_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_7)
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
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_584888d9f3 = True
    with state._heap.frame(state, (local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: BrowserWindow requires construction")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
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
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_844b4f51aa = True
    with state._heap.frame(state, (local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l140_e536a2cffc_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l142_7614050236_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l141_870182163f_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_electron_main_ts_windowValue_6871_c446a7ac17(state, value_5, value_10, value_12)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735 = False
def fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735(state, local_t2p_l143_6d81c35155_0):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_14_5cbf69b735 = True
    with state._heap.frame(state, (local_t2p_l143_6d81c35155_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l143_6d81c35155_0.get()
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
                value_5 = local_t2p_l143_6d81c35155_0.get()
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
                value_8 = local_t2p_l143_6d81c35155_0.get()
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
def fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80(state, local_t2p_l144_afba9a0f90_0):
    "Generated function: fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80"
    global _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_main_ts_t2p_static_fn_15_43dab19c80 = True
    with state._heap.frame(state, (local_t2p_l144_afba9a0f90_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l144_afba9a0f90_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                local_t2p_l145_0cd52f4c23_4 = value_4
                _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_4)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l144_afba9a0f90_0.get()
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
                        local_t2p_l146_e0c98ecf34_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l146_e0c98ecf34_11)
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
                    local_t2p_l147_f90dc91665_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l147_f90dc91665_14
                            value_17 = local_t2p_l145_0cd52f4c23_4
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
                                value_24 = local_t2p_l145_0cd52f4c23_4
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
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
                                value_29 = value_25.cells[value_28].get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l144_afba9a0f90_0.get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = _Vector([], 0)
                                        local_t2p_l148_6d4368a803_35 = _roots.bind(_Cell(value_35))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_37 = _roots.keep(local_t2p_l148_6d4368a803_35)
                                    value_38 = value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_30, value_34, value_39)
                                _stmt_stack[-1].append(value_40)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_41 = local_t2p_l147_f90dc91665_14
                                value_42 = value_41 + 1.0
                                local_t2p_l147_f90dc91665_14 = value_42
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
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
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
