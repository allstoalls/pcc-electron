# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_preload_ts_JsPreloadOwne_8a5f9c5871(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637303732363536633666363136343566373437335f73346137333530373236353663366636313634346637373665363537323566333633353336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_global_8001c27439(self):
        return self._cell(0)

    @property
    def _slot_process_19ed40bf62(self):
        return self._cell(1)

    @property
    def _slot_bridge_17f29b0731(self):
        return self._cell(2)

    @property
    def _slot_ipc_18640e38f2(self):
        return self._cell(3)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(4)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(5)

_linked_fn_t2p_rt_electron_preload_ts_jsWithPreload_021e85f8b8 = False
def fn_t2p_rt_electron_preload_ts_jsWithPreload_021e85f8b8(state, local_t2p_l21673_17dcc253d1_0, local_t2p_l21674_b08e09896e_1):
    "Generated function: fn_t2p_rt_electron_preload_ts_jsWithPreload_021e85f8b8"
    global _linked_fn_t2p_rt_electron_preload_ts_jsWithPreload_021e85f8b8, unit_978244ecfe9e, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_preload_ts_jsWithPreload_021e85f8b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_preload_ts_jsWithPreload_021e85f8b8 = True
    with state._heap.frame(state, (local_t2p_l21673_17dcc253d1_0, local_t2p_l21674_b08e09896e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21673_17dcc253d1_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: preload world is retired")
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
                value_9 = state.global_t2p_rt_electron_preload_ts_owners_776____7cdeea54b1.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l21673_17dcc253d1_0.get()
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
                            value_16 = local_t2p_l21673_17dcc253d1_0.get()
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
                            value_21 = local_t2p_l21673_17dcc253d1_0.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l21674_b08e09896e_1.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            def value_25(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_electron_preload_ts_t2p_static_fn_211d10e88b(state, capture0, capture1)
                                def clone():
                                    value_26 = capture0.get()
                                    value_27 = _Cell(value_26)
                                    value_28 = capture1.get()
                                    value_29 = value_28.clone() if value_28 is not None else None
                                    value_30 = _Cell(value_29)
                                    return value_25(value_27, value_30)
                                return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_211d10e88b, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_211d10e88b), (state, capture0, capture1,))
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
                                value_34 = state.global_t2p_rt_electron_preload_ts_owners_776____7cdeea54b1.get()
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
                                        value_39 = state.global_t2p_rt_electron_preload_ts_owners_776____7cdeea54b1.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = state.global_t2p_rt_electron_preload_ts_owners_776____7cdeea54b1.get()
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

_linked_fn_t2p_rt_electron_preload_ts_jsPreloadBind_c0675cf8a3 = False
def fn_t2p_rt_electron_preload_ts_jsPreloadBind_c0675cf8a3(state, local_t2p_l21675_3d33590158_0):
    "Generated function: fn_t2p_rt_electron_preload_ts_jsPreloadBind_c0675cf8a3"
    global _linked_fn_t2p_rt_electron_preload_ts_jsPreloadBind_c0675cf8a3, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_preload_ts_jsPreloadBind_c0675cf8a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_preload_ts_jsPreloadBind_c0675cf8a3 = True
    with state._heap.frame(state, (local_t2p_l21675_3d33590158_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_electron_preload_ts_owners_776____7cdeea54b1.get()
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
                        value_8 = _Cell("t2p: Electron native import requires its active isolated preload owner")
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
                value_10 = state.global_t2p_rt_electron_preload_ts_owners_776____7cdeea54b1.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = state.global_t2p_rt_electron_preload_ts_owners_776____7cdeea54b1.get()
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
                local_t2p_l21676_5535d746aa_20 = value_20
                _roots.scopes[-1].append(local_t2p_l21676_5535d746aa_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l21675_3d33590158_0.get()
                value_23 = value_22 == "contextBridge"
                if value_23:
                    try:
                        value_24 = local_t2p_l21676_5535d746aa_20
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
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
                value_28 = local_t2p_l21675_3d33590158_0.get()
                value_29 = value_28 == "ipcRenderer"
                if value_29:
                    try:
                        value_30 = local_t2p_l21676_5535d746aa_20
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _roots.operands[0].append(value_35)
                        return value_35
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
                value_36 = local_t2p_l21675_3d33590158_0.get()
                value_37 = value_36 == "process"
                if value_37:
                    try:
                        value_38 = local_t2p_l21676_5535d746aa_20
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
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
                value_42 = local_t2p_l21675_3d33590158_0.get()
                value_43 = "t2p: Electron preload native binding is not admitted: " + value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_44)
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

_linked_fn_t2p_rt_electron_preload_ts_jsPreloadOwne_2e8826e0a7 = False
def fn_t2p_rt_electron_preload_ts_jsPreloadOwne_2e8826e0a7(state, local_t2p_l21677_ce57c555e1_0, local_t2p_l21678_dae12374ce_1, local_t2p_l21679_dc493fe1c9_2, local_t2p_l21680_8ea5a0151c_3):
    "Generated function: fn_t2p_rt_electron_preload_ts_jsPreloadOwne_2e8826e0a7"
    global _linked_fn_t2p_rt_electron_preload_ts_jsPreloadOwne_2e8826e0a7, unit_13c958c86578, unit_232313f05355, unit_51fda80c043a, unit_536a46dafb24, unit_59bd8e19b0fc, unit_7687066f878b, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_preload_ts_jsPreloadOwne_2e8826e0a7:
        from pcc_node_runtime.runtime.units.runtime_source import node_process_b9b1ec8d20 as unit_13c958c86578
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source import electron_ipc_a463f69fea as unit_536a46dafb24
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        from pcc_js.runtime.units.runtime_source import standard_globals_36d2477e07 as unit_7687066f878b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_preload_ts_jsPreloadOwne_2e8826e0a7 = True
    with state._heap.frame(state, (local_t2p_l21677_ce57c555e1_0, local_t2p_l21678_dae12374ce_1, local_t2p_l21679_dc493fe1c9_2, local_t2p_l21680_8ea5a0151c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = [_Cell(item) for item in ("Object", "Reflect", "String", "Boolean", "Number", "Array", "JSON", "Promise", "Error", "TypeError", "RangeError", "ReferenceError", "SyntaxError", "Symbol", "Map", "Set", "WeakMap", "WeakSet", "parseInt", "parseFloat", "isNaN", "isFinite", "undefined", "NaN", "Infinity",)]
                        value_6 = _Vector(value_5, 25)
                        local_t2p_l21681_148e0c4912_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l21681_148e0c4912_6)
                    value_9 = value_8
                local_t2p_l21682_e626d2ae84_9 = value_9
                _roots.scopes[-1].append(local_t2p_l21682_e626d2ae84_9)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_11 = _Vector([], 0)
                        local_t2p_l21683_5a66320f75_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l21683_5a66320f75_11)
                    value_14 = value_13
                local_t2p_l21684_e07f9ba81d_14 = value_14
                _roots.scopes[-1].append(local_t2p_l21684_e07f9ba81d_14)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l21685_cd4b421750_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l21685_cd4b421750_15
                            value_18 = local_t2p_l21682_e626d2ae84_9
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l21684_e07f9ba81d_14
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l21682_e626d2ae84_9
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l21685_cd4b421750_15
                                value_30 = value_29
                                if math.isnan(value_30):
                                    value_30 = 0
                                elif math.isinf(value_30):
                                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                else:
                                    value_30 = int(value_30)
                                value_31 = int(value_30) & ((1 << 64) - 1)
                                if value_31 < 0 or value_31 >= len(value_28.cells):
                                    raise PortableFault(1, None)
                                value_32 = value_28.cells[value_31].get()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_35 = local_t2p_l21685_cd4b421750_15
                                value_36 = value_35 + 1.0
                                local_t2p_l21685_cd4b421750_15 = value_36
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
                value_37 = local_t2p_l21684_e07f9ba81d_14
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = value_38.capacity
                try:
                    value_38.cells.append(_Cell("process"))
                    value_40 = len(value_38.cells)
                    value_38.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                    if value_38.capacity != value_39:
                        value_38.owner = object()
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
                value_41 = local_t2p_l21684_e07f9ba81d_14
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = value_42.capacity
                try:
                    value_42.cells.append(_Cell("globalThis"))
                    value_44 = len(value_42.cells)
                    value_42.capacity = value_43 if value_44 <= value_43 else max(value_44, max(1, value_43 * 2))
                    if value_42.capacity != value_43:
                        value_42.owner = object()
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
                value_45 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("Electron isolated preload global")
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l21684_e07f9ba81d_14
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(False)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_48, value_49, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l21686_41a79275ee_53 = value_53
                _roots.scopes[-1].append(local_t2p_l21686_41a79275ee_53)
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("Electron sandbox process")
                _stmt_stack[-1].append(value_59)
                with _roots.heap.scope_context:
                    try:
                        value_60 = [_Cell(item) for item in ("argv", "contextIsolated", "sandboxed", "platform",)]
                        value_61 = _Vector(value_60, 4)
                        local_t2p_l21687_12040b4daa_61 = _roots.bind(_Cell(value_61))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l21687_12040b4daa_61)
                    value_64 = value_63
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_58, value_59, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                local_t2p_l21688_33ce0d67d2_67 = value_67
                _roots.scopes[-1].append(local_t2p_l21688_33ce0d67d2_67)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = _Vector([], 0)
                        local_t2p_l21689_6991456172_69 = _roots.bind(_Cell(value_69))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_71 = _roots.keep(local_t2p_l21689_6991456172_69)
                    value_72 = value_71
                local_t2p_l21690_94cc018e4f_72 = value_72
                _roots.scopes[-1].append(local_t2p_l21690_94cc018e4f_72)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l21691_b7e4ebea16_73 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_75 = local_t2p_l21691_b7e4ebea16_73
                            value_76 = local_t2p_l21678_dae12374ce_1.get()
                            if value_76 is None:
                                raise PortableFault(1, None)
                            value_77 = value_76.get()
                            value_78 = len(value_77.cells)
                            value_79 = int(value_78) & ((1 << 64) - 1)
                            value_80 = float(value_79)
                            value_81 = value_75 < value_80
                            value_82 = value_81
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_82:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_83 = local_t2p_l21690_94cc018e4f_72
                                if value_83 is None:
                                    raise PortableFault(1, None)
                                value_84 = value_83.get()
                                _stmt_stack[-1].append(value_84)
                                value_85 = local_t2p_l21678_dae12374ce_1.get()
                                _stmt_stack[-1].append(value_85)
                                if value_85 is None:
                                    raise PortableFault(1, None)
                                value_86 = value_85.get()
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l21691_b7e4ebea16_73
                                value_88 = value_87
                                if math.isnan(value_88):
                                    value_88 = 0
                                elif math.isinf(value_88):
                                    value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                                else:
                                    value_88 = int(value_88)
                                value_89 = int(value_88) & ((1 << 64) - 1)
                                if value_89 < 0 or value_89 >= len(value_86.cells):
                                    raise PortableFault(1, None)
                                value_90 = value_86.cells[value_89].get()
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = value_84.capacity
                                try:
                                    value_84.cells.append(_Cell(value_92))
                                    value_94 = len(value_84.cells)
                                    value_84.capacity = value_93 if value_94 <= value_93 else max(value_94, max(1, value_93 * 2))
                                    if value_84.capacity != value_93:
                                        value_84.owner = object()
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
                                value_95 = local_t2p_l21691_b7e4ebea16_73
                                value_96 = value_95 + 1.0
                                local_t2p_l21691_b7e4ebea16_73 = value_96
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
                value_97 = local_t2p_l21688_33ce0d67d2_67
                value_98 = _storage._copy_722c8d56560652(value_97, False)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("argv")
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l21690_94cc018e4f_72
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_99, value_100, value_104)
            except (_Return, _Thrown) as _stmt_error:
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
                value_106 = local_t2p_l21688_33ce0d67d2_67
                value_107 = _storage._copy_722c8d56560652(value_106, False)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("contextIsolated")
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(True)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_108, value_109, value_112)
            except (_Return, _Thrown) as _stmt_error:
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
                value_114 = local_t2p_l21688_33ce0d67d2_67
                value_115 = _storage._copy_722c8d56560652(value_114, False)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell("sandboxed")
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(True)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_116, value_117, value_120)
            except (_Return, _Thrown) as _stmt_error:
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
                value_122 = local_t2p_l21688_33ce0d67d2_67
                value_123 = _storage._copy_722c8d56560652(value_122, False)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell("platform")
                _stmt_stack[-1].append(value_125)
                value_126 = unit_13c958c86578.fn_t2p_rt_node_process_ts_jsNodePlatform_14_d8421e7df6(state)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_124, value_125, value_129)
            except (_Return, _Thrown) as _stmt_error:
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
                value_131 = local_t2p_l21686_41a79275ee_53
                value_132 = _storage._copy_722c8d56560652(value_131, False)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("process")
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l21688_33ce0d67d2_67
                value_136 = _storage._copy_722c8d56560652(value_135, False)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_133, value_134, value_137)
            except (_Return, _Thrown) as _stmt_error:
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
                value_139 = local_t2p_l21686_41a79275ee_53
                value_140 = _storage._copy_722c8d56560652(value_139, False)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell("globalThis")
                _stmt_stack[-1].append(value_142)
                value_143 = local_t2p_l21686_41a79275ee_53
                value_144 = _storage._copy_722c8d56560652(value_143, False)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_141, value_142, value_145)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l21692_9040175d39_146 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_148 = local_t2p_l21692_9040175d39_146
                            value_149 = local_t2p_l21682_e626d2ae84_9
                            if value_149 is None:
                                raise PortableFault(1, None)
                            value_150 = value_149.get()
                            value_151 = len(value_150.cells)
                            value_152 = int(value_151) & ((1 << 64) - 1)
                            value_153 = float(value_152)
                            value_154 = value_148 < value_153
                            value_155 = value_154
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_155:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_156 = local_t2p_l21686_41a79275ee_53
                                value_157 = _storage._copy_722c8d56560652(value_156, False)
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = local_t2p_l21682_e626d2ae84_9
                                if value_159 is None:
                                    raise PortableFault(1, None)
                                value_160 = value_159.get()
                                _stmt_stack[-1].append(value_160)
                                value_161 = local_t2p_l21692_9040175d39_146
                                value_162 = value_161
                                if math.isnan(value_162):
                                    value_162 = 0
                                elif math.isinf(value_162):
                                    value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                                else:
                                    value_162 = int(value_162)
                                value_163 = int(value_162) & ((1 << 64) - 1)
                                if value_163 < 0 or value_163 >= len(value_160.cells):
                                    raise PortableFault(1, None)
                                value_164 = value_160.cells[value_163].get()
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = local_t2p_l21682_e626d2ae84_9
                                if value_166 is None:
                                    raise PortableFault(1, None)
                                value_167 = value_166.get()
                                _stmt_stack[-1].append(value_167)
                                value_168 = local_t2p_l21692_9040175d39_146
                                value_169 = value_168
                                if math.isnan(value_169):
                                    value_169 = 0
                                elif math.isinf(value_169):
                                    value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                else:
                                    value_169 = int(value_169)
                                value_170 = int(value_169) & ((1 << 64) - 1)
                                if value_170 < 0 or value_170 >= len(value_167.cells):
                                    raise PortableFault(1, None)
                                value_171 = value_167.cells[value_170].get()
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_158, value_165, value_174)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_176 = local_t2p_l21692_9040175d39_146
                                value_177 = value_176 + 1.0
                                local_t2p_l21692_9040175d39_146 = value_177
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
                value_178 = local_t2p_l21686_41a79275ee_53
                value_179 = _storage._copy_722c8d56560652(value_178, False)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell("NaN")
                _stmt_stack[-1].append(value_181)
                if 0.0 == 0.0:
                    value_182 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_182 = 0.0 / 0.0
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_180, value_181, value_185)
            except (_Return, _Thrown) as _stmt_error:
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
                value_187 = local_t2p_l21686_41a79275ee_53
                value_188 = _storage._copy_722c8d56560652(value_187, False)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell("Infinity")
                _stmt_stack[-1].append(value_190)
                if 0.0 == 0.0:
                    value_191 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_191 = 1.0 / 0.0
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_189, value_190, value_194)
            except (_Return, _Thrown) as _stmt_error:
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
                        def value_196():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_preload_ts_t2p_static_fn_26381bd236(state, _Cell(argument0))
                            def clone():
                                return value_196()
                            return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_26381bd236, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_26381bd236), (state, ))
                        value_197 = _roots.keep(value_196())
                        value_198 = _roots.keep(unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_197))
                        local_t2p_l21693_d97ecf95ef_198 = _roots.bind(_Cell(value_198))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_200 = _roots.keep(local_t2p_l21693_d97ecf95ef_198)
                    value_201 = value_200
                local_t2p_l21694_e4afeb24ed_201 = value_201
                _roots.scopes[-1].append(local_t2p_l21694_e4afeb24ed_201)
            except (_Return, _Thrown) as _stmt_error:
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
                value_203 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell("Electron contextBridge")
                _stmt_stack[-1].append(value_207)
                with _roots.heap.scope_context:
                    try:
                        value_208 = _Cell("exposeInMainWorld")
                        value_209 = _Cell("exposeInIsolatedWorld")
                        value_210 = _Cell("executeInMainWorld")
                        value_211 = _Vector([value_208, value_209, value_210], 3)
                        local_t2p_l21695_faa914fdd9_211 = _roots.bind(_Cell(value_211))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_213 = _roots.keep(local_t2p_l21695_faa914fdd9_211)
                    value_214 = value_213
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(True)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_206, value_207, value_215, value_216)
                _stmt_stack[-1].append(value_217)
                local_t2p_l21696_8c0122d66c_217 = value_217
                _roots.scopes[-1].append(local_t2p_l21696_8c0122d66c_217)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_219 = local_t2p_l21686_41a79275ee_53
                        value_220 = _storage._copy_722c8d56560652(value_219, False)
                        _stmt_stack[-1].append(value_220)
                        value_221 = local_t2p_l21688_33ce0d67d2_67
                        value_222 = _storage._copy_722c8d56560652(value_221, False)
                        _stmt_stack[-1].append(value_222)
                        value_223 = local_t2p_l21696_8c0122d66c_217
                        value_224 = _storage._copy_722c8d56560652(value_223, False)
                        _stmt_stack[-1].append(value_224)
                        value_225 = local_t2p_l21694_e4afeb24ed_201
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = local_t2p_l21680_8ea5a0151c_3.get()
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = unit_536a46dafb24.fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c(state, value_226, value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = local_t2p_l21694_e4afeb24ed_201
                        value_231 = _roots.keep(Type_t2p_rt_electron_preload_ts_JsPreloadOwne_8a5f9c5871(value_220, value_222, value_224, value_229, value_230, True))
                        local_t2p_l21697_0e8a698aa6_231 = _roots.bind(_Cell(value_231))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_233 = _roots.keep(local_t2p_l21697_0e8a698aa6_231)
                    value_234 = value_233
                local_t2p_l21698_7a1defbcd2_234 = value_234
                _roots.scopes[-1].append(local_t2p_l21698_7a1defbcd2_234)
            except (_Return, _Thrown) as _stmt_error:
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
                value_236 = None
                try:
                    value_238 = local_t2p_l21694_e4afeb24ed_201
                    if value_238 is None:
                        raise PortableFault(1, None)
                    value_239 = value_238.get()
                    _stmt_stack[-1].append(value_239)
                    value_237 = value_239
                except PortableFault as value_240:
                    value_236 = value_240
                    value_237 = None
                value_241 = local_t2p_l21698_7a1defbcd2_234
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                def value_243(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_preload_ts_t2p_static_fn_d3f1530530(state, capture0, _Cell(argument1))
                    def clone():
                        value_244 = capture0.get()
                        value_245 = _Cell(value_244)
                        return value_243(value_245)
                    return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_d3f1530530, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_d3f1530530), (state, capture0,))
                value_246 = _roots.keep(value_243(value_242))
                if value_236 is not None:
                    raise value_236
                value_237._cell(0).value = value_246
            except (_Return, _Thrown) as _stmt_error:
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
                value_247 = local_t2p_l21696_8c0122d66c_217
                value_248 = _storage._copy_722c8d56560652(value_247, False)
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell("exposeInMainWorld")
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell("exposeInMainWorld")
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(2.0)
                _stmt_stack[-1].append(value_252)
                value_253 = local_t2p_l21677_ce57c555e1_0.get()
                _stmt_stack[-1].append(value_253)
                value_254 = _storage._copy_722c8d56560652(value_253, False)
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = local_t2p_l21679_dc493fe1c9_2.get()
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = local_t2p_l21694_e4afeb24ed_201
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                def value_260(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_electron_preload_ts_t2p_static_fn_4173c3f609(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_261 = capture0.get()
                        value_262 = _storage._copy_722c8d56560652(value_261, True)
                        value_263 = _Cell(value_262)
                        value_264 = capture1.get()
                        value_265 = _Cell(value_264)
                        value_266 = capture2.get()
                        value_267 = _Cell(value_266)
                        return value_260(value_263, value_265, value_267)
                    return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_4173c3f609, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_4173c3f609), (state, capture0, capture1, capture2,))
                value_268 = _roots.keep(value_260(value_255, value_257, value_259))
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_251, value_252, value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell(value_270)
                _stmt_stack[-1].append(value_271)
                value_272 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_249, value_250, value_271)
            except (_Return, _Thrown) as _stmt_error:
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
                value_273 = local_t2p_l21698_7a1defbcd2_234
                _roots.operands[0].append(value_273)
                return value_273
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

def fn_t2p_rt_electron_preload_ts_jsPreloadStar_3b77a23330(state, local_t2p_l21699_a7a3e83caa_0, local_t2p_l21700_640dd87c8c_1) -> None:
    "Generated function: fn_t2p_rt_electron_preload_ts_jsPreloadStar_3b77a23330"
    with state._heap.frame(state, (local_t2p_l21699_a7a3e83caa_0, local_t2p_l21700_640dd87c8c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21699_a7a3e83caa_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l21700_640dd87c8c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_preload_ts_t2p_static_fn_dc6ec24380(state, capture0)
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_dc6ec24380, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_dc6ec24380), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_preload_ts_jsWithPreload_021e85f8b8(state, value_4, value_11)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_preload_ts_jsPreloadReti_a1835d5de6 = False
def fn_t2p_rt_electron_preload_ts_jsPreloadReti_a1835d5de6(state, local_t2p_l21701_0c02e5dfb3_0) -> None:
    "Generated function: fn_t2p_rt_electron_preload_ts_jsPreloadReti_a1835d5de6"
    global _linked_fn_t2p_rt_electron_preload_ts_jsPreloadReti_a1835d5de6, unit_536a46dafb24
    if not _linked_fn_t2p_rt_electron_preload_ts_jsPreloadReti_a1835d5de6:
        from pcc_electron.runtime.units.runtime_source import electron_ipc_a463f69fea as unit_536a46dafb24
        _linked_fn_t2p_rt_electron_preload_ts_jsPreloadReti_a1835d5de6 = True
    with state._heap.frame(state, (local_t2p_l21701_0c02e5dfb3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21701_0c02e5dfb3_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_536a46dafb24.fn_t2p_rt_electron_ipc_ts_jsIpcRetire_5144__7f69aaa785(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = None
                try:
                    value_9 = local_t2p_l21701_0c02e5dfb3_0.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                if value_7 is not None:
                    raise value_7
                value_8._cell(5).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_preload_ts_t2p_static_fn_820dc8ed03(state, local_t2p_l21702_547e4afc2d_0, local_t2p_l21703_72ad02c250_1):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_820dc8ed03"
    with state._heap.frame(state, (local_t2p_l21702_547e4afc2d_0, local_t2p_l21703_72ad02c250_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21702_547e4afc2d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l21703_72ad02c250_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_preload_ts_jsWithPreload_021e85f8b8(state, value_4, value_6)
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

_linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_211d10e88b = False
def fn_t2p_rt_electron_preload_ts_t2p_static_fn_211d10e88b(state, local_t2p_l21704_05a1fbb5c6_0, local_t2p_l21705_97468a56fd_1):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_211d10e88b"
    global _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_211d10e88b, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_211d10e88b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_211d10e88b = True
    with state._heap.frame(state, (local_t2p_l21704_05a1fbb5c6_0, local_t2p_l21705_97468a56fd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l21704_05a1fbb5c6_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        def value_5(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_electron_preload_ts_t2p_static_fn_820dc8ed03(state, capture0, _Cell(argument1))
                            def clone():
                                value_6 = capture0.get()
                                value_7 = _Cell(value_6)
                                return value_5(value_7)
                            return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_820dc8ed03, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_820dc8ed03), (state, capture0,))
                        value_8 = _roots.keep(value_5(value_4))
                        value_9 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(value_8))
                        local_t2p_l21706_2c702490e8_9 = _roots.bind(_Cell(value_9))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l21706_2c702490e8_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l21707_cdab47dcbd_14 = value_14
                _roots.scopes[-1].append(local_t2p_l21707_cdab47dcbd_14)
            except (_Return, _Thrown) as _stmt_error:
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
                            value_18 = local_t2p_l21705_97468a56fd_1.get()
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
                                value_20 = local_t2p_l21707_cdab47dcbd_14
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

def fn_t2p_rt_electron_preload_ts_t2p_static_fn_26381bd236(state, local_t2p_l21708_a71fc95581_0):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_26381bd236"
    with state._heap.frame(state, (local_t2p_l21708_a71fc95581_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21708_a71fc95581_0.get()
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

def fn_t2p_rt_electron_preload_ts_t2p_static_fn_d3f1530530(state, local_t2p_l21709_79614a9dbe_0, local_t2p_l21710_9985e7f190_1):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_d3f1530530"
    with state._heap.frame(state, (local_t2p_l21709_79614a9dbe_0, local_t2p_l21710_9985e7f190_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21709_79614a9dbe_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l21710_9985e7f190_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_preload_ts_jsWithPreload_021e85f8b8(state, value_4, value_6)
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

_linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_4173c3f609 = False
def fn_t2p_rt_electron_preload_ts_t2p_static_fn_4173c3f609(state, local_t2p_l21711_e79ef0795a_0, local_t2p_l21712_f8573f40d3_1, local_t2p_l21713_f815697856_2, local_t2p_l21714_befa5e012e_3, local_t2p_l21715_b60f8bd0d4_4):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_4173c3f609"
    global _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_4173c3f609, unit_51fda80c043a, unit_59bd8e19b0fc, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_4173c3f609:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_4173c3f609 = True
    with state._heap.frame(state, (local_t2p_l21711_e79ef0795a_0, local_t2p_l21712_f8573f40d3_1, local_t2p_l21713_f815697856_2, local_t2p_l21714_befa5e012e_3, local_t2p_l21715_b60f8bd0d4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l21715_b60f8bd0d4_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l21716_3999912f3e_9 = value_9
                _roots.scopes[-1].append(local_t2p_l21716_3999912f3e_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l21716_3999912f3e_9
                value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                value_13 = value_12 != 4
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: contextBridge API key conversion needs native evidence")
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
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l21711_e79ef0795a_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l21716_3999912f3e_9
                if value_19.tag != 4:
                    raise PortableFault(1, None)
                value_20 = value_19._read(0)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l21715_b60f8bd0d4_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l21713_f815697856_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l21712_f8573f40d3_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_59bd8e19b0fc.fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3(state, value_18, value_21, value_26, value_28, value_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

_linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_dc6ec24380 = False
def fn_t2p_rt_electron_preload_ts_t2p_static_fn_dc6ec24380(state, local_t2p_l21717_305d131c60_0):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_dc6ec24380"
    global _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_dc6ec24380, unit_5f1acd6a945c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_dc6ec24380:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_dc6ec24380 = True
    with state._heap.frame(state, (local_t2p_l21717_305d131c60_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21717_305d131c60_0.get()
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
                value_5 = local_t2p_l21717_305d131c60_0.get()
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
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

def fn_t2p_rt_electron_preload_ts_owners_776____35634cac78(state):
    "Generated function: fn_t2p_rt_electron_preload_ts_owners_776____35634cac78"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71920_ad7f0cc5dd_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71920_ad7f0cc5dd_1)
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

def fn_t2p_rt_electron_preload_ts_t2p_u7432705f_f061121764(state):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_u7432705f_f061121764"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_preload_ts_owners_776____35634cac78(state)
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
